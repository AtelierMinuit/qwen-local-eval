import unittest
from eval import evaluate, complete
from unittest.mock import patch, MagicMock
import json


class EvaluationTests(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(evaluate('{"x":7}', {"x":7}), (True, True))

    def test_wrong_type(self):
        self.assertEqual(evaluate('{"x":true}', {"x":1}), (True, False))

    def test_extra_key(self):
        self.assertEqual(evaluate('{"x":7,"y":0}', {"x":7}), (True, False))

    def test_invalid_json(self):
        self.assertEqual(evaluate('text', {}), (False, False))

    def test_non_object(self):
        self.assertEqual(evaluate('[]', {}), (False, False))

    def test_insecure_endpoint(self):
        with self.assertRaises(ValueError):
            complete("http://example.com/v1", "qwen", None, "test", 5)

    @patch("eval.urlopen")
    def test_mock_transport(self, urlopen):
        response = MagicMock()
        response.read.return_value = json.dumps({"choices":[{"message":{"content":"{}"}}]})
        urlopen.return_value.__enter__.return_value = response
        self.assertEqual(complete("http://localhost:11434/v1","qwen",None,"test",5), "{}")
        request = urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "http://localhost:11434/v1/chat/completions")
        self.assertNotIn("Authorization", request.headers)
