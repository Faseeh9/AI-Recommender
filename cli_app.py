"""
cli_app.py - Interactive Terminal AI Movie Recommender
Provides a command-line interface to input user preferences and display ranked recommendations.
"""

import sys
from movies_data import get_all_genres, get_all_tags
from recommender import RecommendationEngine


def print_banner():
    print("=" * 65)
    print("      AI MOVIE RECOMMENDATION ENGINE (HYBRID MATCHING)      ")
    print("=" * 65)
    print(" Match your exact movie preferences using Rule-Based Filtering,")
    print(" Jaccard Set Similarity, and Cosine Vector Scoring.\n")


def display_numbered_list(items, title):
    print(f"\n--- Available {title} ---")
    cols = 3
    for i, item in enumerate(items, 1):
        print(f"[{i:2d}] {item:<22}", end="" if i % cols != 0 else "\n")
    if len(items) % cols != 0:
        print()


def get_user_selections(items, prompt_text):
    print(f"\nEnter the numbers of your preferred {prompt_text} (separated by commas or spaces):")
    raw_input = input("> ").strip()
    if not raw_input:
        return []
    
    selected = set()
    tokens = raw_input.replace(",", " ").split()
    for token in tokens:
        if token.isdigit():
            idx = int(token) - 1
            if 0 <= idx < len(items):
                selected.add(items[idx])
    return sorted(list(selected))


def main():
    print_banner()
    engine = RecommendationEngine()
    
    available_genres = get_all_genres()
    available_tags = get_all_tags()

    while True:
        # 1. Select Genres
        display_numbered_list(available_genres, "Genres")
        user_genres = get_user_selections(available_genres, "genres")
        print(f" [✓] Selected Genres: {', '.join(user_genres) if user_genres else 'Any'}")

        # 2. Select Tags
        display_numbered_list(available_tags, "Interest Tags")
        user_tags = get_user_selections(available_tags, "tags")
        print(f" [✓] Selected Tags: {', '.join(user_tags) if user_tags else 'Any'}")

        # 3. Rule-Based Filters
        print("\n--- Rule-Based Filters ---")
        try:
            rating_str = input("Minimum IMDb Rating cutoff (0.0 - 10.0, press Enter for 0.0): ").strip()
            min_rating = float(rating_str) if rating_str else 0.0
        except ValueError:
            min_rating = 0.0

        try:
            year_str = input("Earliest Release Year cutoff (e.g., 2000, press Enter for 1900): ").strip()
            min_year = int(year_str) if year_str else 1900
        except ValueError:
            min_year = 1900

        # 4. Algorithm Selection
        print("\n--- Select Matching Logic ---")
        print("[1] Hybrid Algorithm (Rules + Jaccard + Cosine Vector) [RECOMMENDED]")
        print("[2] Jaccard Similarity Only (Categorical Set Overlap)")
        print("[3] Cosine Similarity Only (Vector Space Scoring)")
        print("[4] Rule-Based Filter Only (Strict Rating/Year criteria)")
        algo_choice = input("Choice [1-4] (default 1): ").strip()

        algo_map = {"1": "hybrid", "2": "jaccard", "3": "cosine", "4": "rule_only"}
        algorithm = algo_map.get(algo_choice, "hybrid")

        # 5. Generate Recommendations
        print("\n" + "[*] Computing AI Recommendation Scores..." + "\n")
        recommendations = engine.recommend(
            user_genres=user_genres,
            user_tags=user_tags,
            min_rating=min_rating,
            min_year=min_year,
            algorithm=algorithm,
            top_n=5
        )

        # 6. Display Recommendations
        print("=" * 65)
        print(f" TOP {len(recommendations)} MOVIE RECOMMENDATIONS ({algorithm.upper()} MODE)")
        print("=" * 65)

        if not recommendations:
            print("\n [X] No movies matched your strict filter rules!")
            print("Try lowering your minimum IMDb rating or earliest release year.")
        else:
            for rank, movie in enumerate(recommendations, 1):
                match = movie["match"]
                pct = match["match_percentage"]
                bar_len = int(pct / 5)
                progress_bar = "=" * bar_len + "-" * (20 - bar_len)
                
                print(f"\n#{rank}  {movie['title']} ({movie['year']}) -- IMDb * {movie['rating']}")
                print(f"    Match Score: [{progress_bar}] {pct}%")
                print(f"    Director:    {movie['director']}")
                print(f"    Genres:      {', '.join(movie['genres'])}")
                print(f"    Tags:        {', '.join(movie['tags'])}")
                print(f"    Match Why:   " + " | ".join(match["reasons"]))
                print(f"    Summary:     {movie['description']}")
                print("-" * 65)

        # Prompt for repeat
        print("\nWould you like to try another recommendation search?")
        again = input("(y/n): ").strip().lower()
        if again != 'y':
            print("\nThank you for using AI Movie Recommender! Goodbye!\n")
            break


if __name__ == "__main__":
    main()
