import unittest
from unittest.mock import patch

from app import config
from app.services import agent_service
from app.services.errors import ServiceError

WEATHER = {"city": "Pune", "temperature": 28.4, "condition": "Clouds", "humidity": 60, "wind_speed": 3.1}


class ExtractCityTests(unittest.TestCase):
    def test_finds_city_in_common_phrasings(self):
        cases = {
            "what's the weather in Mumbai today?": "Mumbai",
            "weather in new york": "New York".lower(),
            "What is the weather like in Pune?": "Pune",
            "weather for Delhi please": "Delhi",
        }
        for query, expected in cases.items():
            self.assertEqual(agent_service.extract_city(query).lower(), expected.lower(), query)

    def test_falls_back_to_default_city(self):
        for query in ["weather", "how is the weather", "weather for tomorrow", "weather today"]:
            self.assertEqual(agent_service.extract_city(query), config.DEFAULT_CITY, query)


class RouteQueryTests(unittest.TestCase):
    def test_weather_query_uses_weather_service(self):
        with patch.object(agent_service.weather_service, "get_current_weather", return_value=WEATHER) as get:
            result = agent_service.route_query("Weather in Pune?")
        get.assert_called_once_with("Pune")
        self.assertIn("28.4°C", result)

    def test_task_query_lists_titles(self):
        tasks = [{"_id": "1", "title": "Write report"}, {"_id": "2", "title": "Review PR"}]
        with patch.object(agent_service.task_service, "list_tasks", return_value=tasks):
            result = agent_service.route_query("show my tasks")
        self.assertEqual(result, "- Write report\n- Review PR")

    def test_empty_task_list(self):
        with patch.object(agent_service.task_service, "list_tasks", return_value=[]):
            self.assertEqual(agent_service.route_query("tasks"), "No tasks found.")

    def test_news_query_numbers_headlines(self):
        news = [{"title": "A"}, {"title": "B"}]
        with patch.object(agent_service.news_service, "get_tech_news", return_value=news):
            self.assertEqual(agent_service.route_query("latest news"), "1. A\n2. B")

    def test_github_query(self):
        events = [{"type": "PushEvent", "repo": "me/app"}]
        with patch.object(agent_service.github_service, "get_recent_activity", return_value=events):
            self.assertEqual(agent_service.route_query("my github"), "- PushEvent: me/app")

    def test_unknown_query_goes_to_gemini(self):
        with patch.object(agent_service, "ask_gemini", return_value="42") as ask:
            self.assertEqual(agent_service.route_query("What is 6 x 7?"), "42")
        ask.assert_called_once_with("What is 6 x 7?")

    def test_briefing_phrase_wins_over_other_keywords(self):
        with patch.object(agent_service, "generate_my_day", return_value="brief") as day:
            self.assertEqual(agent_service.route_query("plan my day around my tasks"), "brief")
        day.assert_called_once()

    def test_service_errors_propagate_for_direct_tool_queries(self):
        with patch.object(
            agent_service.weather_service, "get_current_weather", side_effect=ServiceError("down", 502)
        ):
            with self.assertRaises(ServiceError):
                agent_service.route_query("weather")


class GenerateMyDayTests(unittest.TestCase):
    def test_builds_prompt_from_all_sources(self):
        with patch.object(agent_service.weather_service, "get_current_weather", return_value=WEATHER), \
             patch.object(agent_service.news_service, "get_tech_news", return_value=[{"title": "Big launch"}]), \
             patch.object(agent_service.task_service, "list_tasks", return_value=[{"title": "Ship feature"}]), \
             patch.object(agent_service, "ask_gemini", return_value="ok") as ask:
            self.assertEqual(agent_service.generate_my_day(), "ok")

        prompt = ask.call_args.args[0]
        self.assertIn("28.4°C", prompt)
        self.assertIn("Big launch", prompt)
        self.assertIn("Ship feature", prompt)

    def test_one_failing_source_does_not_break_the_briefing(self):
        with patch.object(agent_service.weather_service, "get_current_weather", side_effect=ServiceError("x", 502)), \
             patch.object(agent_service.news_service, "get_tech_news", return_value=[{"title": "Big launch"}]), \
             patch.object(agent_service.task_service, "list_tasks", side_effect=ServiceError("db", 503)), \
             patch.object(agent_service, "ask_gemini", return_value="ok") as ask:
            self.assertEqual(agent_service.generate_my_day(), "ok")

        prompt = ask.call_args.args[0]
        self.assertEqual(prompt.count("Unavailable right now."), 2)
        self.assertIn("Big launch", prompt)


if __name__ == "__main__":
    unittest.main()
