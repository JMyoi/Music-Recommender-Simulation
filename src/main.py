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
    print(f"Loaded songs: {len(songs)}")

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

    print("\nTop recommendations\n" + "=" * 72)
    for index, rec in enumerate(recommendations, start=1):
        song, score, explanation = rec
        reasons = [reason.strip() for reason in explanation.split(";") if reason.strip()]

        print(f"\n{index}. {song['title']}")
        print(f"   Final Score : {score:.2f}")
        print("   Reasons     :")
        for reason in reasons:
            print(f"   - {reason}")

    print("\n" + "=" * 72)


if __name__ == "__main__":
    main()
