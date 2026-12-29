import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from backend import app


class AlertBatchTests(unittest.TestCase):
    cities = [
        dict(name="A & B", lat=26.14, lon=91.73),
        dict(name="C", lat=26.15, lon=91.74),
    ]

    def test_mixed_observations_are_not_retried_or_reordered(self):
        def lookup(lat, lon, location_name=None):
            if location_name != "C":
                return None
            return dict(rainfall=12, window_days=7, seven_day_total=84,
                        source="fixture", status="ok")

        with patch.object(app, "CITIES", self.cities), \
             patch.object(app, "get_live_rainfall", side_effect=lookup) as fetch:
            rows = app.get_alerts(use_live=True, month=7)
        self.assertEqual(fetch.call_count, 2)
        self.assertEqual([row["name"] for row in rows], ["A & B", "C"])
        self.assertEqual(rows[0]["weather_status"], "climate_fallback")
        self.assertEqual(rows[1]["rainfall_mm"], 12)

    def test_simulation_avoids_live_lookups(self):
        with patch.object(app, "CITIES", self.cities), patch.object(app, "get_live_rainfall") as fetch:
            rows = app.get_alerts(use_live=False, month=7)
        fetch.assert_not_called()
        self.assertEqual([row["simulation_month"] for row in rows], [7, 7])

    def test_cap_is_test_only_and_names_are_escaped(self):
        row = dict(self.cities[0], level="HIGH")
        with patch.object(app, "get_alerts", return_value=[row]):
            root = ElementTree.fromstring(app.get_cap_feed().body)
        ns = "{urn:oasis:names:tc:emergency:cap:1.2}"
        self.assertEqual(root.findtext(ns + "status"), "Test")
        self.assertEqual(root.findtext(".//" + ns + "areaDesc"), "A & B")
        self.assertNotIn("gov.in", root.findtext(ns + "sender"))
