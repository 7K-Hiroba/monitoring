#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "usage: $0 BASE_URL" >&2
  exit 2
fi

BASE=$1
TIMEOUT=${HIROBA_GRAFANA_STARTUP_TIMEOUT_SECONDS:-90}
if [[ ! "$TIMEOUT" =~ ^[1-9][0-9]*$ ]]; then
  echo "HIROBA_GRAFANA_STARTUP_TIMEOUT_SECONDS must be a positive integer" >&2
  exit 2
fi

for ((attempt = 1; attempt <= TIMEOUT; attempt++)); do
  if curl -fsS "$BASE/api/health" >/dev/null 2>&1; then
    exit 0
  fi
  sleep 1
done

printf 'Grafana did not become healthy within %s seconds\n' "$TIMEOUT" >&2
exit 1
