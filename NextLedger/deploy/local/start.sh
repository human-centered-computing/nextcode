#!/usr/bin/env bash
set -euo pipefail
nextledger-abci -state-dir /node/app -listen tcp://127.0.0.1:26658 &
abci_pid=$!
cometbft start --home /node --proxy_app tcp://127.0.0.1:26658 --rpc.laddr tcp://0.0.0.0:26657 --rpc.unsafe=false --p2p.pex=false &
consensus_pid=$!
nextledger-api -home /node &
api_pid=$!
trap 'kill -TERM "$api_pid" "$consensus_pid" "$abci_pid" 2>/dev/null || true; wait || true' EXIT
trap 'exit 0' TERM INT
# A child failure stops the whole node rather than leaving a misleading healthy relay.
wait -n "$abci_pid" "$consensus_pid" "$api_pid"
exit 1
