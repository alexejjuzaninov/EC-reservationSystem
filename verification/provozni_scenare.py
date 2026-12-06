"""Four C10 operations against an isolated Compose project.

Start the project first: docker compose -p swi-c09c10 up -d --build
The script stops only that project's primary database and always starts it again.
"""

import datetime as dt
import os
import pathlib
import subprocess
import time
import urllib.error
import urllib.request

from overeni_rezervaci import ANNA, ILYA, MARK, STATION, api, booking_state, find_slot, sql


PROJECT = os.environ.get("COMPOSE_PROJECT_NAME", "swi-c09c10")
if PROJECT != "swi-c09c10":
    raise SystemExit("C10 runs only in the isolated swi-c09c10 Compose project")
os.environ["COMPOSE_PROJECT_NAME"] = PROJECT

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "zadani" / "dukazy" / "c10_provozni_scenare.txt"
COMPOSE = ["docker", "compose", "-p", PROJECT]
lines = []


def note(value):
    print(value)
    lines.append(value)


def command(*args):
    result = subprocess.run([*COMPOSE, *args], cwd=ROOT, text=True,
                            capture_output=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError(f"docker compose {' '.join(args)}: {result.stderr[-700:]}")
    return result.stdout


def http(path, timeout=40):
    request = urllib.request.Request("http://127.0.0.1:18080/api" + path,
                                     headers={"X-Demo-User": ANNA})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code


def ready(seconds=90):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        try:
            if http("/users", timeout=3) == 200:
                return
        except Exception:
            pass
        time.sleep(2)
    raise RuntimeError("API did not recover within the expected time")


def db_ready(seconds=90):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        try:
            if sql("SELECT 1") == "1":
                return
        except Exception:
            pass
        time.sleep(2)
    raise RuntimeError("Primary database did not recover")


def require(label, actual, expected):
    note(f"{label}: expected {expected}; actual {actual}")
    if actual != expected:
        raise AssertionError(f"{label}: {actual!r} != {expected!r}")


def main():
    note(f"C10 · {dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')}")
    commit = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
    note(f"Commit: {commit}; project: {PROJECT}; test data: demo users and future slot")
    ready()
    start, end = find_slot()
    payload = {"stationId": STATION, "startAt": start, "endAt": end}
    note(f"Slot: {start} – {end}")

    note("\n1. Successful booking")
    status, draft = api("/bookings", actor=ANNA, body=payload)
    require("Create HTTP", status, 201)
    first = draft["id"]
    status, pending = api(f"/bookings/{first}/confirm", actor=ANNA, body={})
    require("Request HTTP", status, 200)
    require("Request state", pending["status"], "PENDING_APPROVAL")
    status, confirmed = api(f"/bookings/{first}/decision", actor=ILYA, body={"approve": True})
    require("Approve HTTP", status, 200)
    require("Approve response", confirmed["status"], "CONFIRMED")
    require("Independent DB read", booking_state(first), "CONFIRMED")
    note(f"Booking ID: {first}")

    note("\n2. Overlap rejection")
    status, draft = api("/bookings", actor=MARK, body=payload)
    require("Second create HTTP", status, 201)
    second = draft["id"]
    status, _ = api(f"/bookings/{second}/confirm", actor=MARK, body={})
    require("Second confirm HTTP", status, 409)
    require("Rejected draft DB state", booking_state(second), "DRAFT")
    require("Confirmed booking survives", booking_state(first), "CONFIRMED")
    note("Routine overlap returns 409; no ERROR log is needed for this domain decision.")

    note("\n3. Primary DB outage and recovery")
    started = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    stopped = False
    try:
        command("stop", "db-primary")
        stopped = True
        status = http("/bookings", timeout=45)
        require("Read while DB unavailable", status, 503)
        log = command("logs", "--since", started, "--no-color", "app")
        relevant = [row for row in log.splitlines() if any(token in row for token in
                    ("ERROR", "Request processing failed", "CannotGetJdbcConnection", "PSQLException", "Connection refused"))]
        note("Relevant app log lines (max 8):")
        for row in relevant[:8]:
            note(row[:300])
        if not any("Database unavailable during GET /api/bookings" in row for row in relevant):
            raise AssertionError("Operation and outcome are missing from the diagnostic log")
    finally:
        if stopped:
            command("start", "db-primary")
    db_ready()
    ready()
    require("Read after DB recovery", http("/bookings"), 200)
    require("Persisted booking after DB recovery", booking_state(first), "CONFIRMED")

    note("\n4. Application restart")
    command("restart", "app")
    ready()
    require("Persisted booking after app restart", booking_state(first), "CONFIRMED")
    next_start, next_end = find_slot()
    status, next_draft = api("/bookings", actor=ANNA,
                             body={"stationId": STATION, "startAt": next_start, "endAt": next_end})
    require("New operation after restart", status, 201)
    require("New draft DB state", booking_state(next_draft["id"]), "DRAFT")
    note(f"New draft ID: {next_draft['id']}")
    log = command("logs", "--tail", "140", "--no-color", "app")
    startup = [row for row in log.splitlines() if "Starting ReservationApplication" in row or "Started ReservationApplication" in row]
    for row in startup[-2:]:
        note(row[:300])
    note("\nVerdict: four scenarios passed; DB state checked separately from logs.")


if __name__ == "__main__":
    try:
        main()
    finally:
        OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
