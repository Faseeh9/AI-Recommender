"""
test_recommender.py - Automated Unit Tests for Recommendation Engine
"""

import unittest
from recommender import (
    jaccard_similarity,
    cosine_similarity_tags,
    text_to_vector,
    cosine_similarity_vectors,
    RecommendationEngine
)


class TestRecommenderEngine(unittest.TestCase):

    def test_jaccard_similarity(self):
        set_a = {"Sci-Fi", "Action"}
        set_b = {"Sci-Fi", "Action", "Thriller"}
        set_c = {"Comedy", "Romance"}

        # Identical sets -> 1.0
        self.assertEqual(jaccard_similarity(set_a, set_a), 1.0)
        # 2 elements shared out of 3 total -> 2/3 = 0.6667
        self.assertAlmostEqual(jaccard_similarity(set_a, set_b), 2.0 / 3.0, places=3)
        # Disjoint sets -> 0.0
        self.assertEqual(jaccard_similarity(set_a, set_c), 0.0)
        # Empty sets -> 0.0
        self.assertEqual(jaccard_similarity(set(), set()), 0.0)

    def test_cosine_similarity(self):
        vec1 = text_to_vector("mind bending futuristic space adventure")
        vec2 = text_to_vector("space travel futuristic sci-fi")
        vec3 = text_to_vector("romantic comedy jazz music")

        sim_1_2 = cosine_similarity_vectors(vec1, vec2)
        sim_1_3 = cosine_similarity_vectors(vec1, vec3)

        self.assertGreater(sim_1_2, 0.0)
        self.assertEqual(sim_1_3, 0.0)

    def test_rule_filtering(self):
        sample_dataset = [
            {"id": 1, "title": "Old Low Movie", "rating": 6.5, "year": 1990, "genres": {"Drama"}},
            {"id": 2, "title": "New High Movie", "rating": 8.8, "year": 2020, "genres": {"Sci-Fi", "Action"}},
        ]
        engine = RecommendationEngine(dataset=sample_dataset)
        
        # Test rating filter
        filtered = engine.filter_by_rules(sample_dataset, min_rating=8.0)
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0]["title"], "New High Movie")

        # Test year filter
        filtered_year = engine.filter_by_rules(sample_dataset, min_year=2000)
        self.assertEqual(len(filtered_year), 1)
        self.assertEqual(filtered_year[0]["title"], "New High Movie")

        # Test genre filter
        filtered_genre = engine.filter_by_rules(sample_dataset, required_genres={"Sci-Fi"})
        self.assertEqual(len(filtered_genre), 1)

    def test_hybrid_recommendation_ranking(self):
        engine = RecommendationEngine()
        results = engine.recommend(
            user_genres=["Sci-Fi", "Action"],
            user_tags=["mind-bending", "futuristic"],
            min_rating=8.0,
            algorithm="hybrid",
            top_n=3
        )
        self.assertTrue(len(results) > 0)
        self.assertTrue(len(results) <= 3)

        # Inception or Interstellar or Matrix should top the Sci-Fi list
        top_title = results[0]["title"]
        self.assertIn(top_title, ["Inception", "Interstellar", "The Matrix"])
        self.assertTrue(results[0]["match"]["match_percentage"] > 50.0)


if __name__ == "__main__":
    unittest.main()
