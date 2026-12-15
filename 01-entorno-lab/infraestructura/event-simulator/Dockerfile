FROM python:3.11-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY --chown=10001:10001 simulator.py /app/simulator.py
USER 10001:10001

CMD ["python", "/app/simulator.py"]
