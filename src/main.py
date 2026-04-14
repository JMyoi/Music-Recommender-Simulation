"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from recommender import load_songs, recommend_songs


def main() -> None:
    songs = load_songs("data/songs.csv") 

    # Specific taste profile used for song comparisons
    user_prefs = {
        "favorite_genre": "lofi",
        "favorite_mood": "focused",
        "target_energy": 0.42,
        "target_tempo_bpm": 82,
        "target_valence": 0.58,
        "target_danceability": 0.61,
        "likes_acoustic": True,
        "genre": "lofi",
        "mood": "focused",
        "energy": 0.42,
    }

    recommendations = recommend_songs(user_prefs, songs, k=5)

    print("\nTop recommendations:\n")
    for rec in recommendations:
        # You decide the structure of each returned item.
        # A common pattern is: (song, score, explanation)
        song, score, explanation = rec
        print(f"{song['title']} - Score: {score:.2f}")
        print(f"Because: {explanation}")
        print()


if __name__ == "__main__":
    main()
