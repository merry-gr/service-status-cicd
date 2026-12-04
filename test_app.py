import unittest
from app import generate_html, APP_VERSION, SERVICE_NAME


class TestStatusPageGenerator(unittest.TestCase):
    def test_generated_html_contains_expected_info(self):
        html = generate_html("staging", "abc1234")
        self.assertIn(SERVICE_NAME, html)
        self.assertIn(APP_VERSION, html)
        self.assertIn("STAGING", html)
        self.assertIn("abc1234", html)


if __name__ == "__main__":
    unittest.main()