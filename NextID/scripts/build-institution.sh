#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
config="${1:-../nextconfig/harran.edu.tr/NextID}"
image="${2:-nextid:harran-local}"
mkdir -p .institution-build
context="$(mktemp -d .institution-build/harran.XXXXXX)"
trap 'rm -rf -- "$context"' EXIT
python3 scripts/assemble-institution.py "$config" "$context"
docker build --build-arg PRODUCT_IMAGE="${NEXTID_PRODUCT_IMAGE:-nextid:26.8.2-local}" \
 --build-context institution="$context" -f identity/nextid/Dockerfile.institution -t "$image" .
