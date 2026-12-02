FROM golang:1.25.0-bookworm AS build
ARG CORE_COMMIT=0880b4d378f347ab16e54ec677ff50d803f37d62
ARG CORE_TREE=083ecc3cf413b6333ffe47c2b0ce1d91ce84a259
WORKDIR /src
RUN git init && git remote add origin https://github.com/cometbft/cometbft.git \
    && git fetch --depth 1 origin "${CORE_COMMIT}" && git checkout --detach FETCH_HEAD \
    && test "$(git rev-parse HEAD)" = "${CORE_COMMIT}" \
    && test "$(git rev-parse HEAD^{tree})" = "${CORE_TREE}"
RUN CGO_ENABLED=0 go build -trimpath -o /out/cometbft ./cmd/cometbft
FROM debian:bookworm-slim
COPY --from=build /out/cometbft /usr/local/bin/cometbft
COPY --from=build /src/LICENSE /licenses/CometBFT-LICENSE
COPY --from=build /src/NOTICE /licenses/CometBFT-NOTICE
ENTRYPOINT ["/usr/local/bin/cometbft"]
