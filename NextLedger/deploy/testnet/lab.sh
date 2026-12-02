#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LOCAL_UID="$(id -u)" LOCAL_GID="$(id -g)"
umask 077
case "${1:-}" in
  init)
    mkdir -p .runtime
    if [[ -e .runtime/nodes ]]; then
      echo "Existing test state refused; no keys or databases overwritten." >&2; exit 1
    fi
    docker compose build init
    docker compose run --rm --no-deps init
    python3 check_genesis.py
    ;;
  up)
    python3 check_genesis.py
    docker compose up -d --no-build node0 node1 node2 node3
    ;;
  test)
    python3 smoke.py
    ;;
  status)
    docker compose ps
    ;;
  stop)
    docker compose stop node0 node1 node2 node3
    ;;
  *)
    echo "Usage: bash lab.sh {init|up|test|status|stop}" >&2; exit 2
    ;;
esac
