from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
import csv

@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        """Return top k songs ranked by match to user profile."""
        user_dict = {
            "favorite_genre": user.favorite_genre,
            "favorite_mood": user.favorite_mood,
            "target_energy": user.target_energy,
        }
        scored_songs = [
            (song, *score_song(user_dict, song.__dict__))
            for song in self.songs
        ]
        ranked = sorted(
            scored_songs,
            key=lambda item: (item[1], -item[0].id),
            reverse=True,
        )
        return [song for song, _, _ in ranked[:max(0, k)]]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        """Generate a human-readable explanation for why a song is recommended."""
        user_dict = {
            "favorite_genre": user.favorite_genre,
            "favorite_mood": user.favorite_mood,
            "target_energy": user.target_energy,
        }
        score, reasons = score_song(user_dict, song.__dict__)
        return "; ".join(reasons)

def load_songs(csv_path: str) -> List[Dict]:
    """Load and parse songs from a CSV file, converting numeric fields to float/int."""
    songs: List[Dict] = []

    with open(csv_path, "r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            songs.append(
                {
                    "id": int(row["id"]),
                    "title": row["title"],
                    "artist": row["artist"],
                    "genre": row["genre"],
                    "mood": row["mood"],
                    "energy": float(row["energy"]),
                    "tempo_bpm": float(row["tempo_bpm"]),
                    "valence": float(row["valence"]),
                    "danceability": float(row["danceability"]),
                    "acousticness": float(row["acousticness"]),
                }
            )

    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Score a song by genre/mood match and energy closeness, returning (score, reasons)."""
    favorite_genre = user_prefs.get("favorite_genre", user_prefs.get("genre"))
    favorite_mood = user_prefs.get("favorite_mood", user_prefs.get("mood"))
    target_energy = float(user_prefs.get("target_energy", user_prefs.get("energy", 0.5)))

    score = 0.0
    reasons: List[str] = []

    if favorite_genre and song.get("genre") == favorite_genre:
        score += 1.0
        reasons.append("genre match (+1.0)")

    if favorite_mood and song.get("mood") == favorite_mood:
        score += 1.0
        reasons.append("mood match (+1.0)")

    energy_diff = abs(float(song.get("energy", 0.0)) - target_energy)
    energy_similarity = max(0.0, 1.0 - energy_diff)
    energy_contribution = 2.0 * energy_similarity
    score += energy_contribution
    reasons.append(f"energy closeness (+{energy_contribution:.2f})")

    return score, reasons

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Score all songs and return top k ranked by descending score with explanations."""
    scored_songs = [
        (song, *score_song(user_prefs, song))
        for song in songs
    ]

    ranked = sorted(
        scored_songs,
        key=lambda item: (
            item[1],
            -int(item[0].get("id", 0)),
        ),
        reverse=True,
    )

    top_results = ranked[: max(0, k)]
    return [
        (song, score, "; ".join(reasons))
        for song, score, reasons in top_results
    ]
