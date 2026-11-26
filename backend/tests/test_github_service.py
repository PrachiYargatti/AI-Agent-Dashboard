import unittest
from unittest.mock import MagicMock, patch

from app.services import github_service
from app.services.errors import ServiceError


def fake_response(status, payload=None):
    response = MagicMock()
    response.status_code = status
    response.json.return_value = payload if payload is not None else []
    return response


class GithubServiceTests(unittest.TestCase):
    def test_rejects_invalid_usernames_without_calling_github(self):
        with patch.object(github_service.requests, "get") as get:
            for bad in ["", "   ", "../etc/passwd", "a b", "-leading", "x" * 40]:
                with self.assertRaises(ServiceError) as ctx:
                    github_service.get_recent_activity(bad)
                self.assertEqual(ctx.exception.status_code, 400)
            get.assert_not_called()

    def test_strips_quotes_around_username(self):
        with patch.object(github_service.requests, "get", return_value=fake_response(200)) as get:
            github_service.get_recent_activity("'octocat'")
        self.assertIn("/users/octocat/events/public", get.call_args.args[0])

    def test_maps_events(self):
        payload = [
            {"type": "PushEvent", "repo": {"name": "octocat/hello"}, "created_at": "2026-11-26T10:00:00Z"},
            {"type": "WatchEvent", "repo": None},
        ]
        with patch.object(github_service.requests, "get", return_value=fake_response(200, payload)):
            events = github_service.get_recent_activity("octocat")

        self.assertEqual(events[0], {"type": "PushEvent", "repo": "octocat/hello", "created_at": "2026-11-26T10:00:00Z"})
        self.assertIsNone(events[1]["repo"])

    def test_error_status_codes(self):
        cases = {404: 404, 403: 429, 429: 429, 500: 502}
        for upstream, expected in cases.items():
            with patch.object(github_service.requests, "get", return_value=fake_response(upstream)):
                with self.assertRaises(ServiceError) as ctx:
                    github_service.get_recent_activity("octocat")
            self.assertEqual(ctx.exception.status_code, expected)


if __name__ == "__main__":
    unittest.main()
