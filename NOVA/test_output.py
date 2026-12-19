"""Run with python -m unittest -v test_output. No API key required."""
import unittest
from middleware.output_guard import OutputGuard


class OutputChecks(unittest.TestCase):
    def test_examples(self):
        guard = OutputGuard()
        for raw, expected in [
            ("Hello world", "Hello world"),
            ("test@example.org", "[REDACTED_EMAIL]"),
            ("Demo 9876543210", "Demo [REDACTED_PHONE]"),
            ("test@example.org or 9876543210", "[REDACTED_EMAIL] or [REDACTED_PHONE]"),
        ]:
            with self.subTest(raw=raw):
                result, masked, _ = guard.sanitize(raw)
                self.assertEqual(result, expected)
                self.assertEqual(masked, raw != expected)
