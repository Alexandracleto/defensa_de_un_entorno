FROM python:3.11-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --requirement /app/requirements.txt
COPY --chown=10001:10001 app.py rules.json /app/
USER 10001:10001

EXPOSE 514/udp 514/tcp 5000/tcp
CMD ["python", "/app/app.py"]
