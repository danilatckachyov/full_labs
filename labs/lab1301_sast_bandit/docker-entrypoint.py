import os
import subprocess
import sys


def run(command: list[str]) -> int:
    print("+", " ".join(command), flush=True)
    return subprocess.call(command)


mode = os.getenv("LAB_MODE", "test").lower()

if mode == "app":
    os.environ.setdefault("PYTHONPATH", "/app/src")
    from app import app, init_db, require_api_key

    require_api_key()
    init_db()
    host = os.getenv("FLASK_RUN_HOST", "0.0.0.0")
    port = int(os.getenv("FLASK_RUN_PORT", "5000"))
    app.run(host=host, port=port, debug=False)
elif mode == "bandit":
    sys.exit(run(["bandit", "-c", ".bandit", "src/app.py", "-f", "txt"]))
elif mode == "vulnerable-bandit":
    sys.exit(run(["bandit", "src/app_vulnerable.py", "-f", "txt"]))
else:
    sys.exit(run(["pytest", "tests", "-q", "-p", "no:cacheprovider"]))
