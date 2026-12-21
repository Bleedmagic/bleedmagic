import os
import unittest

os.environ.setdefault('ACCESS_TOKEN', 'test-token')
os.environ.setdefault('USER_NAME', 'test-user')

from main import stars_counter


class StarsCounterTests(unittest.TestCase):
    def test_counts_normal_repositories(self):
        data = [
            {'node': {'stargazers': {'totalCount': 3}}},
            {'node': {'stargazers': {'totalCount': 5}}},
        ]

        self.assertEqual(stars_counter(data), 8)

    def test_ignores_null_star_data(self):
        data = [
            {'node': {'stargazers': {'totalCount': 3}}},
            {'node': {'stargazers': None}},
            {'node': None},
            None,
        ]

        self.assertEqual(stars_counter(data), 3)


if __name__ == '__main__':
    unittest.main()
