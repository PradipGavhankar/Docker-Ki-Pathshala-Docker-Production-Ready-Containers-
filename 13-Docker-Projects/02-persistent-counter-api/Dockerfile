FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DATA_DIR=/data

WORKDIR /app
RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid app --home-dir /nonexistent app \
    && mkdir -p /data \
    && chown app:app /data

COPY --chown=app:app app.py .
USER app

EXPOSE 8000
CMD ["python", "app.py"]
