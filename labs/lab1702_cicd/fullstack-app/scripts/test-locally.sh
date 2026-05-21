#!/usr/bin/env bash
set -euo pipefail

(cd frontend && npm install && npm run build)
(cd backend && python -m pip install -r requirements.txt && pytest)

