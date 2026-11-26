import unittest

from app.services.weather_service import describe_weather, summarise_forecast


def entry(dt_txt, temp):
    return {"dt_txt": dt_txt, "main": {"temp": temp}}


class SummariseForecastTests(unittest.TestCase):
    def test_groups_three_hourly_entries_into_daily_min_max(self):
        raw = {
            "list": [
                entry("2026-11-26 09:00:00", 24.0),
                entry("2026-11-26 15:00:00", 31.26),
                entry("2026-11-26 21:00:00", 22.5),
                entry("2026-11-27 09:00:00", 25.0),
            ]
        }

        result = summarise_forecast(raw)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["date"], "2026-11-26")
        self.assertEqual(result[0]["day"], "Thu")
        self.assertEqual(result[0]["temp_max"], 31.3)
        self.assertEqual(result[0]["temp_min"], 22.5)
        self.assertEqual(result[1]["temp_max"], result[1]["temp_min"])

    def test_limits_to_requested_number_of_days(self):
        raw = {"list": [entry(f"2026-11-{day:02d} 12:00:00", 20) for day in range(1, 9)]}
        self.assertEqual(len(summarise_forecast(raw, days=5)), 5)

    def test_empty_forecast(self):
        self.assertEqual(summarise_forecast({}), [])


class DescribeWeatherTests(unittest.TestCase):
    def test_formats_one_line_summary(self):
        text = describe_weather(
            {"city": "Pune", "temperature": 28.4, "condition": "Clouds", "humidity": 60, "wind_speed": 3.1}
        )
        self.assertEqual(
            text, "Weather in Pune: 28.4°C, Clouds (humidity 60%, wind 3.1 m/s)"
        )


if __name__ == "__main__":
    unittest.main()
