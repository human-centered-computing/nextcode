#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LOCAL_UID="$(id -u)" LOCAL_GID="$(id -g)"
umask 077
case "${1:-}" in
 build) docker compose build init ;;
 init) mkdir -p .runtime; docker compose run --rm --no-deps init ;;
 fixtures) docker compose run --rm --no-deps --entrypoint nextledger-lab init fixtures /lab ;;
 up) test -f .runtime/manifest.json; docker compose up -d --no-build --wait --wait-timeout 120 node0 node1 node2 node3 ;;
 test) python3 smoke.py ;;
 status) docker compose ps ;;
 stop) docker compose stop node0 node1 node2 node3 ;;
 *) echo 'Usage: bash lab.sh {build|init|fixtures|up|test|status|stop}' >&2;exit 2 ;;
esac
