#!/usr/bin/env bash
# Inspect a private exported PM2 list. Never restart/deploy/save anything.
set -euo pipefail
base="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "$base/review_tools.py" pm2 "$@"
