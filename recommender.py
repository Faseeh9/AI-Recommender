"""
recommender.py - Recommendation Engine
Implements Rule-Based Filtering, Jaccard Similarity, Cosine Similarity, and Hybrid Scoring.
"""

import math
from collections import Counter
from movies_data import MOVIES


def jaccard_similarity(set_a: set, set_b: set) -> float:
    """
    Calculate Jaccard Similarity index between two sets:
    J(A, B) = |A ∩ B| / |A ∪ B|
    """
    if not set_a and not set_b:
        return 0.0
    
    # Ensure inputs are sets
    s_a = set(set_a)
    s_b = set(set_b)
    
    intersection = len(s_a.intersection(s_b))
    union = len(s_a.union(s_b))
    
    return intersection / union if union > 0 else 0.0


def text_to_vector(text: str) -> Counter:
    """Simple term-frequency vectorizer for text matching."""
    words = [w.strip().lower() for w in text.split() if len(w.strip()) > 2]
    return Counter(words)


def cosine_similarity_vectors(vec1: Counter, vec2: Counter) -> float:
    """
    Compute Cosine Similarity between two term-frequency frequency vectors:
    Cosine(v1, v2) = (v1 · v2) / (||v1|| * ||v2||)
    """
    intersection = set(vec1.keys()) & set(vec2.keys())
    dot_product = sum(vec1[x] * vec2[x] for x in intersection)
    
    sum1 = sum(v ** 2 for v in vec1.values())
    sum2 = sum(v ** 2 for v in vec2.values())
    
    magnitude = math.sqrt(sum1) * math.sqrt(sum2)
    
    if not magnitude:
        return 0.0
    return dot_product / magnitude


def cosine_similarity_tags(tags_a: set, tags_b: set) -> float:
    """Compute Cosine similarity over categorical sets by converting sets to binary vectors."""
    all_tags = list(set(tags_a) | set(tags_b))
    if not all_tags:
        return 0.0
    
    vec_a = Counter({tag: 1 for tag in tags_a})
    vec_b = Counter({tag: 1 for tag in tags_b})
    return cosine_similarity_vectors(vec_a, vec_b)


class RecommendationEngine:
    """
    Hybrid Recommendation Engine supporting:
    - Rule-based filtering (hard cutoffs)
    - Jaccard similarity scoring (tag set overlap)
    - Cosine similarity scoring (vector representation)
    - Combined hybrid weighted scoring
    """

    def __init__(self, dataset=None):
        self.dataset = dataset if dataset is not None else MOVIES

    def filter_by_rules(
        self,
        movies: list,
        min_rating: float = 0.0,
        min_year: int = 1900,
        max_year: int = 2030,
        required_genres: set = None
    ) -> list:
        """
        Rule-Based Filtering layer.
        Keeps only movies meeting all mandatory logical criteria.
        """
        filtered = []
        req_genres = set(required_genres) if required_genres else set()

        for movie in movies:
            # Rule 1: Minimum IMDb Rating
            if movie["rating"] < min_rating:
                continue

            # Rule 2: Release Year Range
            if not (min_year <= movie["year"] <= max_year):
                continue

            # Rule 3: Required Genres (Must match at least one if required_genres given)
            if req_genres and not req_genres.intersection(movie["genres"]):
                continue

            filtered.append(movie)

        return filtered

    def compute_match_score(
        self,
        movie: dict,
        user_genres: set,
        user_tags: set,
        search_query: str = "",
        algorithm: str = "hybrid",
        weights: dict = None
    ) -> dict:
        """
        Compute matching scores and generate human-readable explanation.
        """
        if weights is None:
            weights = {"jaccard": 0.40, "cosine": 0.40, "rating": 0.20}

        u_genres = set(user_genres) if user_genres else set()
        u_tags = set(user_tags) if user_tags else set()

        # 1. Jaccard Similarity (Genre + Tag sets)
        genre_jaccard = jaccard_similarity(u_genres, movie["genres"])
        tag_jaccard = jaccard_similarity(u_tags, movie["tags"])
        jaccard_score = (genre_jaccard * 0.4) + (tag_jaccard * 0.6) if (u_genres or u_tags) else 0.0

        # 2. Cosine Similarity (Vectorized tags & description search)
        all_user_text = " ".join(list(u_tags) + list(u_genres))
        if search_query:
            all_user_text += " " + search_query

        user_vec = text_to_vector(all_user_text)
        movie_text = " ".join(list(movie["tags"]) + list(movie["genres"])) + " " + movie["description"]
        movie_vec = text_to_vector(movie_text)
        
        cosine_score = cosine_similarity_vectors(user_vec, movie_vec)

        # 3. Rating Score (Normalized 0.0 - 1.0)
        rating_score = movie["rating"] / 10.0

        # Combine based on selected algorithm
        if algorithm == "rule_only":
            final_score = rating_score
        elif algorithm == "jaccard":
            final_score = jaccard_score
        elif algorithm == "cosine":
            final_score = cosine_score
        else:  # hybrid
            # If no tags/genres given, fallback smoothly to rating boost
            if not u_genres and not u_tags and not search_query:
                final_score = rating_score
            else:
                final_score = (
                    weights["jaccard"] * jaccard_score +
                    weights["cosine"] * cosine_score +
                    weights["rating"] * rating_score
                )

        # Ensure score is in range 0.0 - 1.0
        final_score = max(0.0, min(1.0, final_score))
        match_percentage = round(final_score * 100, 1)

        # Generate Human-Readable Explanations
        shared_tags = list(u_tags.intersection(movie["tags"]))
        shared_genres = list(u_genres.intersection(movie["genres"]))

        reasons = []
        if shared_genres:
            reasons.append(f"Matches genre(s): {', '.join(shared_genres)}")
        if shared_tags:
            reasons.append(f"Shares tag(s): {', '.join(shared_tags)}")
        if movie["rating"] >= 8.5:
            reasons.append(f"Critically acclaimed (IMDb {movie['rating']})")

        if not reasons:
            reasons.append(f"Overall fit based on {algorithm} similarity algorithm")

        return {
            "score": final_score,
            "match_percentage": match_percentage,
            "jaccard_score": round(jaccard_score, 3),
            "cosine_score": round(cosine_score, 3),
            "rating_score": round(rating_score, 3),
            "reasons": reasons,
            "shared_tags": shared_tags,
            "shared_genres": shared_genres
        }

    def recommend(
        self,
        user_genres: list = None,
        user_tags: list = None,
        search_query: str = "",
        min_rating: float = 0.0,
        min_year: int = 1900,
        max_year: int = 2030,
        algorithm: str = "hybrid",
        top_n: int = 5
    ) -> list:
        """
        Full recommendation workflow:
        1. Apply Rule-based filtering
        2. Calculate Similarity & Match Scores
        3. Rank candidates by match score
        4. Return Top-N recommendations with metadata & explanations
        """
        # Step 1: Filter movies meeting hard logical criteria
        filtered_movies = self.filter_by_rules(
            movies=self.dataset,
            min_rating=min_rating,
            min_year=min_year,
            max_year=max_year,
            required_genres=user_genres
        )

        results = []
        for movie in filtered_movies:
            metrics = self.compute_match_score(
                movie=movie,
                user_genres=user_genres,
                user_tags=user_tags,
                search_query=search_query,
                algorithm=algorithm
            )

            # Build enriched output dict
            movie_res = dict(movie)
            movie_res["genres"] = sorted(list(movie["genres"]))
            movie_res["tags"] = sorted(list(movie["tags"]))
            movie_res["match"] = metrics
            results.append(movie_res)

        # Step 2: Sort descending by match percentage
        results.sort(key=lambda x: (x["match"]["match_percentage"], x["rating"]), reverse=True)

        return results[:top_n]
