# syntax=docker/dockerfile:1

# Release CI should override this mutable tag with an approved base-image digest.
ARG PYTHON_BASE=python:3.14-slim

# The CSV worker uses only Python's standard library.
FROM ${PYTHON_BASE}

# Keep logs visible to the container platform and avoid bytecode in the image.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    INPUT_DIR=/input \
    OUTPUT_FILE=/output/report.json

# Use a fixed runtime location.
WORKDIR /app

# Prepare an output mountpoint owned by the unprivileged worker identity.
RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid app --home-dir /nonexistent app \
    && mkdir -p /output \
    && chown app:app /output

# Copy only the batch program; input data is mounted read-only at runtime.
COPY --chown=app:app worker.py .

# Do not grant the batch process root privileges.
USER app

# Exec form runs one finite job and propagates termination signals.
ENTRYPOINT ["python", "worker.py"]
