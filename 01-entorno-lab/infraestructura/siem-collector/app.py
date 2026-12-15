import ipaddress
import json
import logging
import re
import socket
import threading
import time
import uuid
from collections import defaultdict, deque
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from flask import Flask, jsonify, render_template_string, request


APP_DIR = Path(__file__).resolve().parent
RULES_PATH = APP_DIR / "rules.json"
SYSLOG_HOST = "0.0.0.0"
SYSLOG_PORT = 514
HTTP_HOST = "0.0.0.0"
HTTP_PORT = 5000
MAX_ALERTS = 500
MAX_EVENT_LENGTH = 8192
DEFAULT_SOURCE_IP = "unknown"


def load_rules(path: Path = RULES_PATH) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as rules_file:
        rules = json.load(rules_file)
    if not isinstance(rules, list):
        raise ValueError("rules.json must contain a list")
    for rule in rules:
        if not isinstance(rule, dict) or not rule.get("id") or not rule.get("mode"):
            raise ValueError("Each detection rule must have id and mode")
        for expression in rule.get("patterns", []):
            re.compile(expression, re.IGNORECASE)
    return rules


RULES = load_rules()
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024
ALERTS: deque[dict[str, Any]] = deque(maxlen=MAX_ALERTS)
ALERTS_LOCK = threading.Lock()
FAILURES: dict[str, deque[float]] = defaultdict(deque)
LAST_THRESHOLD_ALERT: dict[str, float] = {}
FAILURES_LOCK = threading.Lock()

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("lab-siem")


DASHBOARD = """<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="refresh" content="10">
  <title>SIEM | Laboratorio defensivo</title>
  <style>
    :root { color-scheme: light; --ink:#172b4d; --muted:#526581; --line:#dce4ef;
      --paper:#fff; --canvas:#f3f6fb; --blue:#1456a0; --red:#a42e31; --amber:#805300; }
    * { box-sizing:border-box }
    body { margin:0; background:var(--canvas); color:var(--ink);
      font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif }
    header { background:var(--paper); border-bottom:1px solid var(--line); padding:22px max(24px,calc((100vw - 1200px)/2)) }
    header h1 { margin:0 0 4px; font-size:1.55rem }
    header p { margin:0; color:var(--muted) }
    main { max-width:1200px; margin:26px auto; padding:0 20px }
    .notice { background:#e9f2ff; border:1px solid #c8dcfb; border-radius:8px;
      padding:12px 16px; margin-bottom:18px }
    .summary { display:flex; gap:12px; margin-bottom:16px; flex-wrap:wrap }
    .card { background:var(--paper); border:1px solid var(--line); border-radius:8px;
      padding:14px 18px; min-width:150px }
    .card strong { display:block; font-size:1.35rem }
    .card span { color:var(--muted); font-size:.88rem }
    .table-wrap { overflow:auto; background:var(--paper); border:1px solid var(--line); border-radius:8px }
    table { border-collapse:collapse; width:100%; min-width:940px }
    th,td { text-align:left; padding:12px 14px; border-bottom:1px solid var(--line); vertical-align:top }
    th { background:#f8faff; color:#344563; font-size:.82rem; text-transform:uppercase; letter-spacing:.03em }
    tr:last-child td { border-bottom:0 }
    .badge { display:inline-block; padding:2px 9px; border-radius:999px; font-size:.8rem; font-weight:650; background:#fff1d6; color:var(--amber) }
    .sim { display:inline-block; border:1px solid #c8dcfb; color:var(--blue); background:#f2f7ff;
      border-radius:4px; padding:1px 6px; font-size:.75rem; margin-left:5px }
    button { border:1px solid #bac8d9; border-radius:5px; background:white; color:var(--blue);
      padding:6px 9px; cursor:pointer }
    button:hover { background:#edf4ff }
    .status { color:var(--muted); font-size:.85rem }
    footer { color:var(--muted); margin:14px 2px }
    @media (max-width:650px) { header { padding:18px 20px } main { margin-top:16px } }
  </style>
</head>
<body>
  <header><h1>SIEM · Laboratorio defensivo</h1>
    <p>Alertas de telemetría autorizada · Panel de actualización periódica</p></header>
  <main>
    <div class="notice"><strong>Modo de simulación:</strong> las acciones de mitigación solo cambian
      el estado de la alerta en memoria. No bloquean direcciones ni modifican sistemas.</div>
    <section class="summary">
      <div class="card"><strong id="total">{{ alerts|length }}</strong><span>Alertas retenidas</span></div>
      <div class="card"><strong>{{ rules_count }}</strong><span>Reglas cargadas</span></div>
      <div class="card"><strong>UDP/TCP 514</strong><span>Syslog en red interna</span></div>
    </section>
    <div class="table-wrap"><table>
      <thead><tr><th>Hora UTC</th><th>Origen</th><th>Activo destino</th><th>Severidad</th>
        <th>Técnica MITRE ATT&amp;CK</th><th>Caso / referencia</th><th>Regla / playbook</th>
        <th>Estado</th><th>Acción</th></tr></thead>
      <tbody id="alerts">
      {% for alert in alerts|reverse %}
        <tr data-id="{{ alert.id }}">
          <td>{{ alert.timestamp }}</td><td>{{ alert.source_ip }}</td><td>{{ alert.destination }}</td>
          <td><span class="badge">{{ alert.severity }}</span></td>
          <td>{{ alert.technique_id }} · {{ alert.technique_name }}</td>
          <td>{{ alert.scenario_id }} · {{ alert.finding_reference }}{% if alert.synthetic %}<span class="sim">SINTÉTICO</span>{% endif %}</td>
          <td>{{ alert.rule_id }} · {{ alert.playbook_id }}</td>
          <td class="status">{{ alert.status }}</td>
          <td><button type="button" onclick="simulateMitigation('{{ alert.id }}')">Mitigar (simulado)</button></td>
        </tr>
      {% endfor %}
      </tbody>
    </table></div>
    <footer>La ingesta y las alertas son volátiles y se pierden al reiniciar el contenedor.
      API local: <code>/api/alerts</code> · Health: <code>/health</code></footer>
  </main>
  <script>
    async function simulateMitigation(id) {
      const response = await fetch(`/api/alerts/${encodeURIComponent(id)}/mitigate`, {
        method: "POST", headers: {"Content-Type": "application/json"},
        body: JSON.stringify({action: "acknowledge"})
      });
      if (response.ok) location.reload();
      else alert("No se pudo actualizar el estado de la alerta.");
    }
  </script>
</body>
</html>"""


def valid_ip(value: Any) -> str | None:
    if not isinstance(value, str):
        return None
    try:
        return str(ipaddress.ip_address(value.strip()))
    except ValueError:
        return None


def infer_channel(message: str) -> str:
    lower = message.lower()
    if "sshd" in lower or "failed password" in lower or "authentication failure" in lower:
        return "auth"
    if "apache" in lower or "access.log" in lower or "http " in lower or "web_" in lower:
        return "web"
    if "sudo" in lower:
        return "host"
    return "unknown"


def event_matches(rule: dict[str, Any], message: str, channel: str) -> bool:
    allowed_channels = rule.get("channels", [])
    if allowed_channels and channel not in allowed_channels:
        return False
    patterns = rule.get("patterns", [])
    if not patterns:
        return False
    return any(re.search(pattern, message, re.IGNORECASE) for pattern in patterns)


def add_alert(rule: dict[str, Any], source_ip: str, destination: str, synthetic: bool) -> dict[str, Any]:
    alert = {
        "id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source_ip": source_ip,
        "destination": destination,
        "severity": rule["severity"],
        "technique_id": rule["technique_id"],
        "technique_name": rule["technique_name"],
        "rule_id": rule["id"],
        "scenario_id": rule["scenario_id"],
        "finding_reference": rule["finding_reference"],
        "playbook_id": rule["playbook_id"],
        "title": rule["title"],
        "status": "abierta",
        "synthetic": synthetic,
    }
    with ALERTS_LOCK:
        ALERTS.append(alert)
    logger.info(json.dumps({"event": "alert", **alert}, ensure_ascii=True))
    return alert


def detect_event(
    message: str,
    channel: str,
    source_ip: str,
    destination: str,
    synthetic: bool = False,
) -> list[dict[str, Any]]:
    if not isinstance(message, str) or not message.strip():
        return []
    message = message[:MAX_EVENT_LENGTH]
    triggered: list[dict[str, Any]] = []
    now = time.monotonic()

    for rule in RULES:
        if not event_matches(rule, message, channel):
            continue
        if rule["mode"] == "threshold":
            key = f'{rule["id"]}:{source_ip}'
            window = int(rule["window_seconds"])
            threshold = int(rule["threshold"])
            with FAILURES_LOCK:
                recent = FAILURES[key]
                while recent and now - recent[0] > window:
                    recent.popleft()
                recent.append(now)
                previous_alert = LAST_THRESHOLD_ALERT.get(key, 0)
                if len(recent) < threshold or now - previous_alert < window:
                    continue
                LAST_THRESHOLD_ALERT[key] = now
            triggered.append(add_alert(rule, source_ip, destination, synthetic))
        elif rule["mode"] == "pattern":
            triggered.append(add_alert(rule, source_ip, destination, synthetic))
    return triggered


def parse_address(message: str, names: tuple[str, ...]) -> str | None:
    for name in names:
        match = re.search(rf"\b{name}=([0-9a-fA-F:.]+)", message)
        if match:
            parsed = valid_ip(match.group(1))
            if parsed:
                return parsed
    return None


def ingest_event(
    message: str,
    channel: str,
    source_ip: str | None = None,
    destination: str | None = None,
    peer_ip: str | None = None,
) -> list[dict[str, Any]]:
    source = valid_ip(source_ip) or parse_address(message, ("src", "source_ip", "client_ip"))
    source = source or valid_ip(peer_ip) or DEFAULT_SOURCE_IP
    target = valid_ip(destination) or parse_address(message, ("dst", "dest", "target"))
    target = target or "172.28.0.40"
    inferred = channel if channel in {"auth", "web", "host"} else infer_channel(message)
    synthetic = "[sim]" in message.lower() or "outcome=simulated" in message.lower()
    return detect_event(message, inferred, source, target, synthetic)


def syslog_udp_listener(listener: socket.socket) -> None:
    while True:
        record, address = listener.recvfrom(65535)
        message = record.decode("utf-8", errors="replace")[:MAX_EVENT_LENGTH]
        ingest_event(message, infer_channel(message), peer_ip=address[0])


def handle_tcp_client(connection: socket.socket, peer_ip: str) -> None:
    with connection:
        buffer = b""
        while True:
            chunk = connection.recv(4096)
            if not chunk:
                break
            buffer += chunk
            if len(buffer) > MAX_EVENT_LENGTH * 4:
                buffer = buffer[-MAX_EVENT_LENGTH * 4 :]
            while b"\n" in buffer:
                record, buffer = buffer.split(b"\n", 1)
                message = record.decode("utf-8", errors="replace")[:MAX_EVENT_LENGTH]
                ingest_event(message, infer_channel(message), peer_ip=peer_ip)
        if buffer:
            message = buffer.decode("utf-8", errors="replace")[:MAX_EVENT_LENGTH]
            ingest_event(message, infer_channel(message), peer_ip=peer_ip)


def syslog_tcp_listener(listener: socket.socket) -> None:
    while True:
        connection, address = listener.accept()
        threading.Thread(
            target=handle_tcp_client,
            args=(connection, address[0]),
            daemon=True,
        ).start()


@app.after_request
def set_security_headers(response: Any) -> Any:
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    return response


@app.get("/health")
def health() -> Any:
    return jsonify(status="ok", rules=len(RULES))


@app.get("/api/alerts")
def get_alerts() -> Any:
    with ALERTS_LOCK:
        alerts = list(ALERTS)
    return jsonify(list(reversed(alerts)))


@app.post("/ingest")
def ingest_http() -> Any:
    if not request.is_json:
        return jsonify(error="Content-Type must be application/json"), 415
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify(error="JSON object required"), 400
    message = payload.get("message")
    if not isinstance(message, str) or not message.strip():
        return jsonify(error="message must be a non-empty string"), 400
    if len(message) > MAX_EVENT_LENGTH:
        return jsonify(error="message exceeds maximum length"), 413
    channel = payload.get("channel", "web")
    if not isinstance(channel, str) or channel not in {"web", "auth", "host"}:
        return jsonify(error="channel must be web, auth, or host"), 400
    alerts = ingest_event(
        message=message,
        channel=channel,
        source_ip=payload.get("source_ip"),
        destination=payload.get("destination"),
        peer_ip=request.remote_addr,
    )
    return jsonify(accepted=True, alerts=alerts), 202


@app.post("/api/alerts/<alert_id>/mitigate")
def simulate_mitigation(alert_id: str) -> Any:
    with ALERTS_LOCK:
        for alert in ALERTS:
            if alert["id"] == alert_id:
                alert["status"] = "mitigación simulada"
                logger.info(json.dumps({
                    "event": "simulated_mitigation",
                    "alert_id": alert_id,
                    "action": "acknowledge",
                }))
                return jsonify(alert=alert, simulated=True), 200
    return jsonify(error="alert not found"), 404


@app.get("/")
def dashboard() -> Any:
    with ALERTS_LOCK:
        alerts = list(ALERTS)
    return render_template_string(DASHBOARD, alerts=alerts, rules_count=len(RULES))


def main() -> None:
    udp_listener = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    tcp_listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        udp_listener.bind((SYSLOG_HOST, SYSLOG_PORT))
        tcp_listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        tcp_listener.bind((SYSLOG_HOST, SYSLOG_PORT))
        tcp_listener.listen()
    except OSError:
        udp_listener.close()
        tcp_listener.close()
        raise

    threading.Thread(
        target=syslog_udp_listener,
        args=(udp_listener,),
        daemon=True,
    ).start()
    threading.Thread(
        target=syslog_tcp_listener,
        args=(tcp_listener,),
        daemon=True,
    ).start()

    from waitress import serve

    serve(app, host=HTTP_HOST, port=HTTP_PORT, threads=8)


if __name__ == "__main__":
    main()
