# syntax=docker/dockerfile:1

# Use the builder's platform for compilation and let BuildKit supply target values.
ARG GO_BUILD_BASE=golang:1.27-alpine
ARG GO_RUNTIME_BASE=gcr.io/distroless/static-debian12:nonroot
FROM --platform=$BUILDPLATFORM ${GO_BUILD_BASE} AS build
ARG TARGETOS
ARG TARGETARCH
WORKDIR /src

# Copy source inputs explicitly so generated artifacts cannot enter the build.
COPY go.mod ./
COPY main.go ./

# Cross-compile the static executable for the requested image platform.
RUN CGO_ENABLED=0 GOOS=${TARGETOS} GOARCH=${TARGETARCH} \
    go build -trimpath -ldflags="-s -w" -o /out/server .

# Keep only the static program in the minimal runtime stage.
FROM ${GO_RUNTIME_BASE} AS runtime
WORKDIR /app
COPY --from=build --chown=65532:65532 /out/server /app/server
USER 65532:65532

# Document the HTTP listener without publishing a host port by default.
EXPOSE 8080

# Use a bounded self-probe, avoiding a shell or additional health package.
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD ["/app/server", "healthcheck"]

# Forward termination to the Go server for graceful shutdown.
STOPSIGNAL SIGTERM
ENTRYPOINT ["/app/server"]
