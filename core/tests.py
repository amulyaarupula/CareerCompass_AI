from django.test import TestCase
from .services import recommend_careers, clean_skills

class CareerMatchingTests(TestCase):
    def test_skill_cleanup(self):
        self.assertEqual(clean_skills("Python, SQL, python"), ["python", "sql"])

    def test_recommendations_return_scores(self):
        results = recommend_careers("Python, SQL")
        self.assertTrue(results)
        self.assertTrue(all(0 <= item["score"] <= 100 for item in results))
