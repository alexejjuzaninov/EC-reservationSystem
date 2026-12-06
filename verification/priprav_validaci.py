"""Prepare two distinct future slots for the C11/C12 participant card.

Start first: docker compose -p swi-validation up -d --build
This script writes only to that project's disposable database.
"""

import datetime as dt
import os
import pathlib
import subprocess
import time
import urllib.parse
import urllib.request

from overeni_rezervaci import ANNA, ILYA, STATION, api, booking_state, find_slot


PROJECT = os.environ.get("COMPOSE_PROJECT_NAME", "swi-validation")
if PROJECT != "swi-validation":
    raise SystemExit("Validation preparation runs only in the swi-validation Compose project")
os.environ["COMPOSE_PROJECT_NAME"] = PROJECT
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "zadani" / "dukazy" / "c11_priprava.txt"


def wait_api():
    deadline = time.monotonic() + 120
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen("http://127.0.0.1:18080/api/users", timeout=3) as response:
                if response.status == 200:
                    return
        except Exception:
            pass
        time.sleep(2)
    raise RuntimeError("Validation API did not start in two minutes")


def different_slot(first_start):
    instant = dt.datetime.fromisoformat(first_start.replace("Z", "+00:00"))
    for offset in range(1, 21):
        candidate = instant + dt.timedelta(days=offset)
        start = candidate.isoformat().replace("+00:00", "Z")
        end = (candidate + dt.timedelta(hours=1)).isoformat().replace("+00:00", "Z")
        query = urllib.parse.urlencode({"startAt": start, "endAt": end})
        status, answer = api(f"/stations/{STATION}/availability?{query}")
        if status == 200 and answer["available"]:
            return start, end
    raise RuntimeError("No second free slot found")


def main():
    wait_api()
    first_start, first_end = find_slot()
    second_start, second_end = different_slot(first_start)
    payload = {"stationId": STATION, "startAt": second_start, "endAt": second_end}
    code, draft = api("/bookings", actor=ANNA, body=payload)
    assert code == 201, f"Create: HTTP {code}"
    booking_id = draft["id"]
    code, pending = api(f"/bookings/{booking_id}/confirm", actor=ANNA, body={})
    assert code == 200 and pending["status"] == "PENDING_APPROVAL"
    code, confirmed = api(f"/bookings/{booking_id}/decision", actor=ILYA, body={"approve": True})
    assert code == 200 and confirmed["status"] == "CONFIRMED"
    assert booking_state(booking_id) == "CONFIRMED"
    commit = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
    result = (f"Commit: {commit}\nA1: {first_start} – {first_end} (free before session)\n"
              f"A2: {second_start} – {second_end}; booking {booking_id}; DB CONFIRMED\n")
    OUTPUT.write_text(result, encoding="utf-8")
    print(result)


if __name__ == "__main__":
    main()
