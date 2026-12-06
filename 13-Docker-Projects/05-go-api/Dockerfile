# syntax=docker/dockerfile:1

# CI should replace mutable tags with organization-approved base-image digests.
ARG GO_BUILD_BASE=golang:1.27-alpine
ARG GO_RUNTIME_BASE=gcr.io/distroless/static-debian12:nonroot

# Compile in the toolchain stage so compilers never enter the runtime image.
FROM ${GO_BUILD_BASE} AS build
WORKDIR /src

# Copy dependency metadata first to preserve cache when application code changes.
COPY go.mod ./
COPY main.go ./

# Produce a static, trimmed binary for the selected Linux target.
RUN CGO_ENABLED=0 GOOS=linux go build -trimpath -ldflags="-s -w" -o /out/server .

# Use a minimal runtime image with no shell or package manager.
FROM ${GO_RUNTIME_BASE} AS runtime
WORKDIR /app

# Copy only the executable and assign ownership to the unprivileged runtime UID.
COPY --from=build --chown=65532:65532 /out/server /app/server
USER 65532:65532

# Record the service port; exposure is configured by the runtime platform.
EXPOSE 8080

# Reuse the app's own bounded health command instead of adding curl to the image.
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD ["/app/server", "healthcheck"]

# Run the server directly so SIGTERM initiates graceful shutdown.
STOPSIGNAL SIGTERM
ENTRYPOINT ["/app/server"]
