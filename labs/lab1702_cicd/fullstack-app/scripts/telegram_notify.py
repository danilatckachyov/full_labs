import os
import sys
from datetime import datetime

import requests


def send_telegram_message(message: str) -> None:
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        print("Telegram credentials are not set")
        return

    response = requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        json={"chat_id": chat_id, "text": message, "parse_mode": "HTML"},
        timeout=10,
    )
    response.raise_for_status()


if __name__ == "__main__":
    status = sys.argv[1] if len(sys.argv) > 1 else "unknown"
    repo = os.environ.get("GITHUB_REPOSITORY", "unknown")
    run_id = os.environ.get("GITHUB_RUN_ID", "unknown")
    marker = "SUCCESS" if status == "success" else "FAILED"
    send_telegram_message(
        f"<b>Deployment {marker}</b>\nRepository: {repo}\nRun ID: {run_id}\nTime: {datetime.now()}"
    )

