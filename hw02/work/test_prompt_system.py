"""Tests for the code AROUND the model in prompt_system.py (no API key, no cost).

Run:  python -m unittest -v test_prompt_system

These use FakeClient, so the model's replies are the ones YOU choose. Three tests are
written for you. They fail (red) until your validate() and run() exist. Fill in the two
TODO replies, make them green, then ADD your own tests: at least one for each kind of
bad reply you saw from a real model (code fences, broken JSON, an unknown label ...).
"""
import unittest

import prompt_system as ps
from client import FakeClient

# TODO: a reply that YOUR validate() accepts (for A: valid JSON; for B: all three sections; for C: bare pytest code)
GOOD_REPLY = "TODO"
# TODO: a reply that YOUR validate() rejects, like one a real model produced (fences, prose before the JSON ...)
BAD_REPLY = "TODO"

CASE = {"code": "def f(x):\n    return x\n", "spec": "f returns x.", "module": "m", "function": "f"}


class TestAroundTheModel(unittest.TestCase):
    def test_good_reply_is_accepted_without_retry(self):
        client = FakeClient(GOOD_REPLY)
        result = ps.run(client, CASE, max_retries=1)
        self.assertTrue(result["ok"])
        self.assertEqual(len(client.calls), 1)

    def test_bad_reply_is_retried_once_with_the_problem_in_the_message(self):
        client = FakeClient(BAD_REPLY, GOOD_REPLY)
        result = ps.run(client, CASE, max_retries=1)
        self.assertTrue(result["ok"])
        self.assertEqual(len(client.calls), 2)
        problems = ps.validate(BAD_REPLY)
        self.assertTrue(problems, "validate() must reject BAD_REPLY")
        retry_message = client.calls[1][1]
        self.assertIn(problems[0], retry_message)   # the model is told what was wrong

    def test_gives_up_after_max_retries(self):
        client = FakeClient(BAD_REPLY, BAD_REPLY, BAD_REPLY)
        result = ps.run(client, CASE, max_retries=1)
        self.assertFalse(result["ok"])
        self.assertEqual(len(client.calls), 2)       # 1 first try + 1 retry, never more
        self.assertEqual(len(result["attempts"]), 2)


if __name__ == "__main__":
    unittest.main()
