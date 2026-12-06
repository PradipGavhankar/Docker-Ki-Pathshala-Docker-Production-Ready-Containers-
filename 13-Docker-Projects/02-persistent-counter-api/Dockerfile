# Use the Dockerfile frontend; CI should override this tag with a reviewed digest.
# syntax=docker/dockerfile:1

# Keep the interpreter base configurable for patching and digest pinning in CI.
ARG PYTHON_BASE=python:3.14-slim

# This app uses only the standard library, so a separate build stage adds no value.
FROM ${PYTHON_BASE}

# Keep Python output in container logs and avoid runtime bytecode writes.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DATA_DIR=/data

# Run the application from a predictable working directory.
WORKDIR /app

# Create a fixed, unprivileged identity and grant it write access only to data.
RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid app --home-dir /nonexistent app \
    && mkdir -p /data \
    && chown app:app /data

# Copy only application code; never copy local state or credentials into the image.
COPY --chown=app:app app.py .

# Drop privileges before starting the application process.
USER app

# Document the API port without exposing it on the host.
EXPOSE 8000

# Exec form keeps Python as PID 1 so it receives container stop signals directly.
CMD ["python", "app.py"]
