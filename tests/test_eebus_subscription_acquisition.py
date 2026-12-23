from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROTOCOL = ROOT / "protocols" / "_candidate" / "msp-0625-feature-data-acquisition.md"
API = ROOT / "api" / "_candidate" / "msp-0625-raw-feature-acquisition.md"
SUBSCRIBED = (
    "Measurement",
    "Setpoint",
    "HVAC",
    "DeviceClassification",
    "ElectricalConnection",
    "DeviceConfiguration",
    "DeviceDiagnosis",
    "LoadControl",
)


def section(path: Path, heading: str) -> str:
    text = path.read_text(encoding="utf-8")
    return text.split(f"\n## {heading}\n", 1)[1].split("\n## ", 1)[0]


class SubscriptionAcquisitionTest(unittest.TestCase):
    def test_protocol_page_lists_each_subscribed_feature(self) -> None:
        text = section(PROTOCOL, "Inbound Subscription-Fed Values")
        rows = [line.strip("| `") for line in text.splitlines() if line.startswith("| `")]
        self.assertEqual(rows, list(SUBSCRIBED))

    def test_protocol_page_states_what_clears_a_stored_value(self) -> None:
        text = section(PROTOCOL, "Inbound Subscription-Fed Values")
        for cause in (
            "| The partner disconnects. |",
            "| Trust in the partner is removed. |",
            "| The partner is no longer trusted for the current connection. |",
            "| Discovery no longer lists the feature, or the feature no longer qualifies above. |",
        ):
            self.assertIn(cause, text)
        self.assertNotIn("on-demand", text)

    def test_api_page_states_the_notified_read(self) -> None:
        text = " ".join(section(API, "Notified data read").split())
        for phrase in (
            "`FeatureNotifiedDataGet`",
            "It is not a sixth method.",
            "time of the message that brought the value",
            "classifier `NOTIFY`",
            "no `raw_request` and no `read_token`",
            "retriable `not_found`",
        ):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
