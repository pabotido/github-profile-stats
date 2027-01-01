"""Tests for app.py that run offline by faking the GitHub API responses."""

import unittest
from unittest.mock import patch

import app

FAKE_USER = {
    "login": "octocat",
    "name": "The Octocat",
    "followers": 10,
    "following": 3,
    "public_repos": 4,
    "created_at": "2011-01-25T18:44:36Z",
    "location": "San Francisco",
}

FAKE_REPOS = [
    {"name": "hello", "fork": False, "stargazers_count": 5, "forks_count": 1, "language": "Python"},
    {"name": "world", "fork": False, "stargazers_count": 2, "forks_count": 0, "language": "Python"},
    {"name": "site", "fork": False, "stargazers_count": 0, "forks_count": 2, "language": "HTML"},
    {"name": "forked", "fork": True, "stargazers_count": 99, "forks_count": 50, "language": "Go"},
]


def fake_get_json(url):
    if url.endswith("/repos?per_page=100&sort=updated"):
        return FAKE_REPOS
    return FAKE_USER


class FetchStatsTest(unittest.TestCase):
    def test_stats_ignore_forks(self):
        with patch.object(app, "get_json", side_effect=fake_get_json):
            stats = app.fetch_stats("octocat")
        self.assertEqual(stats["login"], "octocat")
        self.assertEqual(stats["followers"], 10)
        self.assertEqual(stats["total_stars"], 7)  # fork's 99 stars excluded
        self.assertEqual(stats["total_forks"], 3)
        self.assertEqual(stats["joined"], "2011-01-25")
        self.assertEqual(stats["location"], "San Francisco")
        self.assertEqual(stats["top_repos"][0], ("hello", 5))
        self.assertEqual(stats["languages"][0], ("Python", 2))

    def test_format_stats_mentions_user_and_stars(self):
        with patch.object(app, "get_json", side_effect=fake_get_json):
            text = app.format_stats(app.fetch_stats("octocat"))
        self.assertIn("@octocat", text)
        self.assertIn("Total stars: 7", text)


if __name__ == "__main__":
    unittest.main()


class FormatComparisonTest(unittest.TestCase):
    def test_marks_higher_value(self):
        a = {"login": "a", "followers": 10, "following": 1, "public_repos": 2,
             "total_stars": 3, "total_forks": 0}
        b = {"login": "b", "followers": 5, "following": 1, "public_repos": 9,
             "total_stars": 3, "total_forks": 1}
        text = app.format_comparison(a, b)
        self.assertIn("Followers: 10 *  vs  5", text)
        self.assertIn("Public repos: 2  vs  9 *", text)
