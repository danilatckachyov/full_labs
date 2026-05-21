import os
import subprocess
import sys


def run(command: list[str]) -> int:
    print("+", " ".join(command), flush=True)
    return subprocess.call(command)


mode = os.getenv("LAB_MODE", "test").lower()

if mode == "connection":
    if not os.getenv("GIGACHAT_CREDENTIALS"):
        raise SystemExit("GIGACHAT_CREDENTIALS is required for LAB_MODE=connection")
    sys.exit(run(["python", "src/test_connection.py"]))
elif mode == "client":
    if not os.getenv("GIGACHAT_CREDENTIALS"):
        raise SystemExit("GIGACHAT_CREDENTIALS is required for LAB_MODE=client")
    sys.exit(run(["python", "src/gigachat_client.py"]))
else:
    sys.exit(run(["pytest", "tests", "-q", "-p", "no:cacheprovider"]))

