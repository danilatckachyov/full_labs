#!/usr/bin/env bash
set -euo pipefail

echo "Running npm audit..."
npm audit --audit-level=moderate

echo "Running OWASP ZAP baseline scan..."
docker run --rm -v "$(pwd):/zap/wrk" -t owasp/zap2docker-stable \
  zap-baseline.py -t http://host.docker.internal:3000 \
  -r zap_report.html

echo "Security checks completed"

