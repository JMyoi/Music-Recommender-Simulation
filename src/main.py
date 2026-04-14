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

    user_profiles = {
        "High-Energy Pop": {
            "favorite_genre": "pop",
            "favorite_mood": "happy",
            "target_energy": 0.90,
        },
        "Chill Lofi": {
            "favorite_genre": "lofi",
            "favorite_mood": "focused",
            "target_energy": 0.35,
        },
        "Deep Intense Rock": {
            "favorite_genre": "rock",
            "favorite_mood": "intense",
            "target_energy": 0.88,
        },
        # Adversarial / edge profiles to stress scoring behavior
        "Conflict: Hyper + Sad": {
            "favorite_genre": "pop",
            "favorite_mood": "sad",
            "target_energy": 0.95,
        },
        "No Genre/Mood (Energy Only)": {
            "target_energy": 0.50,
        },
        "Impossible Energy (Out of Range)": {
            "favorite_genre": "lofi",
            "favorite_mood": "chill",
            "target_energy": 1.50,
        },
    }

    for profile_name, user_prefs in user_profiles.items():
        recommendations = recommend_songs(user_prefs, songs, k=5)

        print(f"\nTop recommendations for: {profile_name}\n" + "=" * 72)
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
