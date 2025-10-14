import os
import subprocess
import sys

CHECKS = []

CHECKS.append(("python3", ["python3", "--version"]))
CHECKS.append(("uvicorn import", [sys.executable, "-c", "import uvicorn"]))
CHECKS.append(("fastapi/sqlalchemy import", [sys.executable, "-c", "import fastapi, sqlalchemy"]))
CHECKS.append(("pytest", [sys.executable, "-m", "pytest", "--version"]))
# Optional front-end toolchain
CHECKS.append(("node", ["node", "--version"]))
CHECKS.append(("npm", ["npm", "--version"]))

BACKEND_HEALTH = ("backend health", ["curl", "-s", "http://127.0.0.1:8000/health"]) 
FRONTEND_HEALTH = ("frontend index", ["curl", "-s", "http://127.0.0.1:8080/public/index.html"]) 

for name, cmd in CHECKS:
    print(f"[+] {name}")
    try:
        subprocess.check_call(cmd)
    except subprocess.CalledProcessError as exc:
        print(f"[X] {name} failed: {exc}")

try:
    out = subprocess.check_output(BACKEND_HEALTH[1]).decode().strip()
    if '"ok": true' in out:
        print("[+] backend health: OK")
    else:
        print("[!] backend health response: ", out)
except Exception as exc:  # pylint: disable=broad-except
    print(f"[!] backend health not reachable: {exc}")

try:
    out = subprocess.check_output(FRONTEND_HEALTH[1]).decode().strip()
    if out:
        print("[+] frontend index served on :8080")
except Exception:
    print("[!] frontend not reachable on :8080 (start with: make fe)")
