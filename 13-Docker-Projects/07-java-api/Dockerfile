# syntax=docker/dockerfile:1

# CI should supply reviewed image digests for both the compiler and runtime.
ARG JDK_BASE=eclipse-temurin:25-jdk-alpine
ARG JRE_BASE=eclipse-temurin:25-jre-alpine

# Compile using the JDK in an isolated build stage.
FROM ${JDK_BASE} AS build
WORKDIR /src
COPY Main.java ./
RUN javac --add-modules jdk.httpserver -d /out Main.java

# Ship only the compiled application and JRE, not the compiler or source tree.
FROM ${JRE_BASE} AS runtime
WORKDIR /app
COPY --from=build --chown=10001:10001 /out/ /app/

# Bound JVM heap use relative to the container memory limit.
ENV JAVA_TOOL_OPTIONS="-XX:MaxRAMPercentage=75.0 -XX:+ExitOnOutOfMemoryError"

# Run with a fixed unprivileged UID; the service has no filesystem writes.
USER 10001:10001

# Document the application port; runtime policy controls actual publication.
EXPOSE 8080

# Use the JRE's HTTP client for a health probe without adding curl.
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD ["java", "--add-modules", "jdk.httpserver", "-cp", "/app", "Main", "healthcheck"]

# Forward the normal termination signal and launch Java without a shell wrapper.
STOPSIGNAL SIGTERM
ENTRYPOINT ["java", "--add-modules", "jdk.httpserver", "-cp", "/app", "Main"]
