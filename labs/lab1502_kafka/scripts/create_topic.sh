#!/usr/bin/env bash
set -euo pipefail

docker exec -it lab1502-kafka kafka-topics \
  --bootstrap-server localhost:9092 \
  --create \
  --if-not-exists \
  --topic orders \
  --partitions 3 \
  --replication-factor 1

docker exec -it lab1502-kafka kafka-topics \
  --bootstrap-server localhost:9092 \
  --describe \
  --topic orders

