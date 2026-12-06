# syntax=docker/dockerfile:1

# CI should set this to a reviewed immutable digest for release builds.
ARG PYTHON_BASE=python:3.14-slim

# The sample service has no third-party dependencies, so one lean stage is enough.
FROM ${PYTHON_BASE}

# Keep Python logs in stdout/stderr and prevent bytecode writes at runtime.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Use an explicit application directory.
WORKDIR /app

# Create a stable unprivileged identity; the app does not need OS packages.
RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid app --home-dir /nonexistent app

# Copy only the service source and assign ownership to the runtime user.
COPY --chown=app:app app.py .

# Drop root before running application code.
USER app

# Document the listener; the run/deploy configuration chooses exposure.
EXPOSE 8080

# Probe the app using Python already present in the image.
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/healthz', timeout=2)"]

# Exec form forwards termination signals to the application process.
CMD ["python", "app.py"]
