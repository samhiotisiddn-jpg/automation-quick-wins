#!/usr/bin/env bash
# Review a completed normalized export; no provider calls or notification sends.
set -euo pipefail
base="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "$base/review_tools.py" checkout "$@"
