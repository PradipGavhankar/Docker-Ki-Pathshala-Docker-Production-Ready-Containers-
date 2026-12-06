# syntax=docker/dockerfile:1

# Let the release pipeline supply a reviewed, immutable Python base reference.
ARG PYTHON_BASE=python:3.13-slim

# Install the pinned database driver in a disposable build stage.
FROM ${PYTHON_BASE} AS dependencies
WORKDIR /build
COPY requirements.txt .
RUN python -m pip install --no-cache-dir --prefix=/install -r requirements.txt

# Start the runtime from the same base family without shipping build tooling.
FROM ${PYTHON_BASE} AS runtime
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DB_PASSWORD_FILE=/run/secrets/db_password
WORKDIR /app

# Copy only installed runtime dependencies from the builder.
COPY --from=dependencies /install /usr/local

# Keep application code owned by a fixed non-root UID.
COPY --chown=10001:10001 app.py .
USER 10001:10001

# Document the service port; Compose controls host exposure.
EXPOSE 8000

# Use exec form so Python receives stop signals; Compose can override CMD for migrations.
CMD ["python", "-m", "app"]
