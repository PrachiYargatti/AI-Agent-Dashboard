import unittest
from unittest.mock import patch

from app.services import agent_service
from app.services.errors import ServiceError


class ToolExecutionTests(unittest.TestCase):
    def test_weather_tool_calls_weather_service(self):
        expected = {"city": "Pune", "temperature": 29}
        with patch.object(agent_service.weather_service, "get_current_weather", return_value=expected) as fn:
            self.assertEqual(agent_service._execute_tool("get_current_weather", {"city": "Pune"}), expected)
        fn.assert_called_once_with("Pune")

    def test_news_limit_is_validated(self):
        with self.assertRaises(ValueError):
            agent_service._execute_tool("get_tech_news", {"limit": 99})

    def test_create_task_validates_and_calls_service(self):
        created = {"_id": "abc", "title": "Ship feature", "status": "Pending"}
        with patch.object(agent_service.task_service, "create_task", return_value=created) as fn:
            self.assertEqual(agent_service._execute_tool("create_task", {"title": "Ship feature"}), created)
        fn.assert_called_once_with("Ship feature")

    def test_delete_requires_exact_id(self):
        with self.assertRaises(ValueError):
            agent_service._execute_tool("delete_task", {})

    def test_unknown_tool_is_rejected(self):
        with self.assertRaises(ValueError):
            agent_service._execute_tool("run_shell_command", {"command": "whoami"})

    def test_service_errors_are_not_swallowed_by_dispatcher(self):
        with patch.object(agent_service.weather_service, "get_current_weather", side_effect=ServiceError("offline", 502)):
            with self.assertRaises(ServiceError):
                agent_service._execute_tool("get_current_weather", {"city": "Pune"})


if __name__ == "__main__":
    unittest.main()
