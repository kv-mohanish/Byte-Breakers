import unittest
from app import create_app, QUESTIONS

class QuizTests(unittest.TestCase):
    def setUp(self):
        self.client = create_app().test_client()

    def test_pages(self):
        for url in ["/", "/exam", "/submission_success"]:
            self.assertEqual(self.client.get(url).status_code, 200)
    def test_submit(self):
        valid = {q: choices[0] for q, choices in QUESTIONS.items()}
        self.assertEqual(self.client.post("/submit_exam", json=valid).status_code, 200)
        self.assertEqual(self.client.post("/submit_exam", json={}).status_code, 400)
        valid["q1"] = "invalid"
        self.assertEqual(self.client.post("/submit_exam", json=valid).status_code, 400)
