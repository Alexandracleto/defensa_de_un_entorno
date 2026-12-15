import sys
import unittest
from pathlib import Path

import app as siem

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "event-simulator"),
)
import simulator


class SiemDetectionTests(unittest.TestCase):
    def setUp(self):
        with siem.ALERTS_LOCK:
            siem.ALERTS.clear()
        with siem.FAILURES_LOCK:
            siem.FAILURES.clear()
            siem.LAST_THRESHOLD_ALERT.clear()
        self.client = siem.app.test_client()

    def test_ssh_threshold_emits_one_alert_for_five_events(self):
        message = "[SIM] sshd Failed password src=172.28.0.10 dst=172.28.0.30"
        for _ in range(4):
            self.assertEqual(
                siem.ingest_event(message, "auth")[0:1],
                [],
            )

        alerts = siem.ingest_event(message, "auth")
        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["rule_id"], "RULE-01-ssh-bruteforce")
        self.assertEqual(alerts[0]["scenario_id"], "SIM-01")
        self.assertEqual(alerts[0]["finding_reference"], "VULN-01 (no confirmado)")
        self.assertEqual(alerts[0]["playbook_id"], "PB-01")
        self.assertEqual(alerts[0]["source_ip"], "172.28.0.10")
        self.assertEqual(alerts[0]["destination"], "172.28.0.30")
        self.assertTrue(alerts[0]["synthetic"])

    def test_web_and_sudo_rules_match_only_their_channels(self):
        sql_alert = siem.ingest_event(
            "[SIM] apache access.log UNION SELECT src=172.28.0.10 dst=172.28.0.20",
            "web",
        )
        command_alert = siem.ingest_event(
            "[SIM] apache access.log /bin/sh src=172.28.0.10 dst=172.28.0.20",
            "web",
        )
        sudo_alert = siem.ingest_event(
            "[SIM] sudo COMMAND=/usr/bin/find src=172.28.0.10 dst=172.28.0.30",
            "host",
        )
        wrong_channel = siem.ingest_event("UNION SELECT", "auth")

        self.assertEqual(sql_alert[0]["rule_id"], "RULE-02-sqli-web")
        self.assertEqual(command_alert[0]["rule_id"], "RULE-03-cmd-injection")
        self.assertEqual(sudo_alert[0]["rule_id"], "RULE-04-sudo-privesc")
        self.assertEqual(wrong_channel, [])

    def test_synthetic_source_profiles_cover_all_four_rules(self):
        found = set()
        for profile in ("web", "auth"):
            for template in simulator.EVENTS[profile]:
                message = template.format(source="test-source")
                found.update(
                    alert["rule_id"]
                    for alert in siem.ingest_event(message, "unknown")
                )
        for template in simulator.EVENTS["baseline"]:
            message = template.format(source="test-source")
            self.assertEqual(siem.ingest_event(message, "unknown"), [])
        self.assertEqual(
            found,
            {
                "RULE-01-ssh-bruteforce",
                "RULE-02-sqli-web",
                "RULE-03-cmd-injection",
                "RULE-04-sudo-privesc",
            },
        )

    def test_http_ingest_validates_and_does_not_store_raw_log(self):
        response = self.client.post(
            "/ingest",
            json={
                "channel": "web",
                "message": "[SIM] apache access.log UNION SELECT token=do-not-retain",
                "source_ip": "172.28.0.10",
                "destination": "172.28.0.20",
            },
        )
        self.assertEqual(response.status_code, 202)
        alert = response.get_json()["alerts"][0]
        self.assertEqual(alert["rule_id"], "RULE-02-sqli-web")
        self.assertNotIn("message", alert)
        self.assertNotIn("do-not-retain", response.get_data(as_text=True))

        bad_channel = self.client.post(
            "/ingest",
            json={"channel": [], "message": "ordinary log"},
        )
        self.assertEqual(bad_channel.status_code, 400)

    def test_mitigation_is_an_in_memory_acknowledgement_only(self):
        alert = siem.ingest_event("[SIM] apache access.log /bin/sh", "web")[0]
        response = self.client.post(f"/api/alerts/{alert['id']}/mitigate")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.get_json()["simulated"])
        self.assertEqual(
            response.get_json()["alert"]["status"],
            "mitigación simulada",
        )

    def test_health_and_dashboard_are_available(self):
        self.assertEqual(self.client.get("/health").status_code, 200)
        siem.ingest_event("[SIM] apache access.log /bin/sh", "web")
        page = self.client.get("/")
        self.assertEqual(page.status_code, 200)
        self.assertIn("Mitigar (simulado)", page.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
