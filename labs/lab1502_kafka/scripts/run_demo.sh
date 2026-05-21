#!/usr/bin/env bash
set -euo pipefail

docker compose up -d
bash scripts/create_topic.sh
python src/producer.py

