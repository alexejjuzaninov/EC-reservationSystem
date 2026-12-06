"""Build and exercise the release candidate with real PostgreSQL in Compose.

Run from the repository root: py verification/release_check.py
Requires Java 21, Maven, Python 3 and Docker Compose. Uses fixed local ports from
compose.yaml; stop other copies of this app first. Never removes database volumes.
"""

import datetime as dt
import hashlib
import os
import pathlib
import shutil
import subprocess
import sys
import time
import urllib.request


ROOT = pathlib.Path(__file__).resolve().parents[1]
PROJECT = "swi-release-check"
OUTPUT = ROOT / "zadani" / "dukazy" / "c09_release_run.txt"
ENV = {**os.environ, "COMPOSE_PROJECT_NAME": PROJECT, "PYTHONIOENCODING": "utf-8"}
MAVEN = shutil.which("mvn") or shutil.which("mvn.cmd")
report = []


def run(label, args, *, selected=False):
    result = subprocess.run(args, cwd=ROOT, env=ENV, text=True, capture_output=True,
                            encoding="utf-8", errors="replace")
    report.append(f"\n{label}\n$ {' '.join(map(str, args))}\nexit={result.returncode}")
    if selected:
        report.extend(row.rstrip() for row in result.stdout.splitlines()
                      if row.startswith(("OK", "TEST OK", "Zkušební")))
    else:
        report.extend(row.rstrip() for row in (result.stdout + result.stderr).splitlines()[-12:])
    print(f"{label}: exit {result.returncode}")
    if result.returncode:
        raise RuntimeError(f"{label} failed; see {OUTPUT}")
    return result.stdout.strip()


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
    raise RuntimeError("API did not start in two minutes")


def main():
    report.append(f"C09 release check · {dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')}")
    report.append(f"OS: {sys.platform}; Python: {sys.version.split()[0]}; project: {PROJECT}")
    report.append(f"Source commit: {run('Source identity', ['git', 'rev-parse', 'HEAD'])}")
    dirty = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT,
                           capture_output=True, text=True).stdout.strip()
    report.append("Working tree: " + ("dirty; inspect diff before release" if dirty else "clean"))
    if not MAVEN:
        raise RuntimeError("Maven is not available on PATH")
    run("Maven build", [MAVEN, "-B", "-ntp", "clean", "verify"])
    jar = ROOT / "target" / "reservation-preview-0.1.0.jar"
    if not jar.is_file():
        raise RuntimeError("Maven did not produce the expected JAR")
    report.append(f"Artifact: {jar.relative_to(ROOT)}; SHA-256: {hashlib.sha256(jar.read_bytes()).hexdigest()}")
    try:
        run("Compose build and start", ["docker", "compose", "-p", PROJECT, "up", "-d", "--build"])
        wait_api()
        report.append("API smoke: GET /api/users -> 200")
        for script in ("overeni_rezervaci.py", "overeni_paralelniho_schvaleni.py",
                       "overeni_soubehu_a_expirace.py", "overeni_politiky_stanice.py"):
            run(script, [sys.executable, "verification/" + script], selected=True)
        schema = run("Schema version", ["docker", "compose", "-p", PROJECT, "exec", "-T",
                                        "db-primary", "psql", "-U", "postgres", "-d", "ec_reservation",
                                        "-At", "-c", "SELECT version FROM public.flyway_schema_history "
                                        "WHERE success ORDER BY installed_rank DESC LIMIT 1"])
        report.append(f"Latest successful Flyway migration: V{schema.splitlines()[-1]}")
        report.append("RESULT: PASS for this automated build, smoke and integration run")
    finally:
        down = subprocess.run(["docker", "compose", "-p", PROJECT, "down"], cwd=ROOT,
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        report.append(f"Compose stopped without deleting volumes: exit={down.returncode}")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        report.append(f"RESULT: FAIL · {type(error).__name__}: {error}")
        raise
    finally:
        OUTPUT.write_text("\n".join(row.rstrip() for row in report) + "\n", encoding="utf-8")
