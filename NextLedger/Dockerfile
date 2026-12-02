# syntax=docker/dockerfile:1
FROM golang:1.25.0-bookworm@sha256:81dc45d05a7444ead8c92a389621fafabc8e40f8fd1a19d7e5df14e61e98bc1a AS core
ARG CORE_COMMIT=0880b4d378f347ab16e54ec677ff50d803f37d62
ARG CORE_TREE=083ecc3cf413b6333ffe47c2b0ce1d91ce84a259
WORKDIR /core
RUN git init && git remote add origin https://github.com/cometbft/cometbft.git && git fetch --depth 1 origin "$CORE_COMMIT" && git checkout --detach FETCH_HEAD && test "$(git rev-parse HEAD^{tree})" = "$CORE_TREE"
RUN --mount=type=cache,target=/go/pkg/mod --mount=type=cache,target=/root/.cache/go-build CGO_ENABLED=0 go build -trimpath -o /out/cometbft ./cmd/cometbft
FROM golang:1.25.0-bookworm@sha256:81dc45d05a7444ead8c92a389621fafabc8e40f8fd1a19d7e5df14e61e98bc1a AS app
WORKDIR /src
COPY app/go.mod app/go.sum ./
RUN --mount=type=cache,target=/go/pkg/mod go mod download && go mod verify
COPY app/ ./
RUN --mount=type=cache,target=/go/pkg/mod --mount=type=cache,target=/root/.cache/go-build go test ./... && go vet ./... && CGO_ENABLED=0 go build -trimpath -o /out/ ./cmd/...
FROM debian:bookworm-slim@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl && rm -rf /var/lib/apt/lists/*
COPY --from=core /out/cometbft /usr/local/bin/cometbft
COPY --from=core /core/LICENSE /licenses/CometBFT-LICENSE
COPY --from=core /core/NOTICE /licenses/CometBFT-NOTICE
COPY --from=app /out/ /usr/local/bin/
COPY LICENSE /licenses/NextLedger-LICENSE
COPY deploy/local/start.sh /usr/local/bin/start-nextledger
USER 10001:10001
EXPOSE 8080
HEALTHCHECK --interval=5s --timeout=4s --start-period=30s --retries=12 CMD curl -fsS http://127.0.0.1:8080/health || exit 1
ENTRYPOINT ["/bin/bash", "/usr/local/bin/start-nextledger"]
