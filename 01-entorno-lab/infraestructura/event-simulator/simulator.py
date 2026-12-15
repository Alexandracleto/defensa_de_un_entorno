import os
import socket
import time
from datetime import datetime, timezone


COLLECTOR_HOST = "siem-collector"
COLLECTOR_PORT = 514
SOURCE_NAME = os.environ.get("SOURCE_NAME", "event-simulator")
PROFILE = os.environ.get("EVENT_PROFILE", "baseline")
INTERVAL = max(5, int(os.environ.get("EVENT_INTERVAL_SECONDS", "30")))

EVENTS = {
    "baseline": [
        "[SIM] BASELINE source={source} status=healthy",
        "[SIM] SHELL_BEHAVIOR_MARKER source={source} case=HOST-00 outcome=simulated",
    ],
    "web": [
        "[SIM] WEB_INPUT_ANOMALY apache access.log case=WEB-01 src=172.28.0.10 dst=172.28.0.20 outcome=simulated",
        "[SIM] SQLI_SIGNATURE_TEST apache access.log case=WEB-02 src=172.28.0.10 dst=172.28.0.20 signature=UNION SELECT outcome=simulated",
        "[SIM] CMD_SIGNATURE_TEST apache access.log case=WEB-03 src=172.28.0.10 dst=172.28.0.20 signature=/bin/sh outcome=simulated",
    ],
    "auth": [
        "[SIM] Failed password for test-user sshd source={source} src=172.28.0.10 dst=172.28.0.30 case=AUTH-01 outcome=simulated",
        "[SIM] Failed password for test-user sshd source={source} src=172.28.0.10 dst=172.28.0.30 case=AUTH-01 outcome=simulated",
        "[SIM] Failed password for test-user sshd source={source} src=172.28.0.10 dst=172.28.0.30 case=AUTH-01 outcome=simulated",
        "[SIM] Failed password for test-user sshd source={source} src=172.28.0.10 dst=172.28.0.30 case=AUTH-01 outcome=simulated",
        "[SIM] Failed password for test-user sshd source={source} src=172.28.0.10 dst=172.28.0.30 case=AUTH-01 outcome=simulated",
        "[SIM] sudo: test-user COMMAND=/usr/bin/find source={source} src=172.28.0.10 dst=172.28.0.30 case=HOST-01 outcome=simulated",
    ],
}


def send_event(message: str) -> None:
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    record = (
        f"<134>1 {timestamp} {SOURCE_NAME} synthetic-event - - - {message}\n"
    ).encode("utf-8")
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
        client.sendto(record, (COLLECTOR_HOST, COLLECTOR_PORT))
    print(message, flush=True)


def main() -> None:
    if PROFILE not in EVENTS:
        raise ValueError(f"Unknown EVENT_PROFILE: {PROFILE}")
    event_templates = EVENTS[PROFILE]
    while True:
        for template in event_templates:
            send_event(template.format(source=SOURCE_NAME))
        time.sleep(INTERVAL)


if __name__ == "__main__":
    main()
