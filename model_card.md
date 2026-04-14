# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

**MoodMatch 1.0**

A lightweight song recommender that matches user preferences (genre, mood, energy) to songs in a catalog.

---

## 2. Intended Use  

**What it does:**  
MoodMatch generates a ranked list of songs (top 5) that match a user's stated genre, mood, and energy level preferences.

**Who it's for:**  
This is an educational recommender built for classroom exploration and learning, *not* for real production use. It assumes users can articulate their preferences clearly ("I want lofi + chill + low energy").

**Assumptions:**  
- Users know what genre and mood they want.
- Energy level (a continuous scale from 0 to 1) is a good proxy for how "upbeat" a song feels.
- Genre and mood tags are accurate and consistent across the dataset.

---

## 3. How the Model Works  

**The Idea:**  
MoodMatch scores each song by checking how well it matches what the user wants. Higher scores = better matches.

**Scoring Rules:**  
1. **Genre match:** If the song's genre matches the user's favorite, add +1.0 point.
2. **Mood match:** If the song's mood matches the user's favorite, add +1.0 point.
3. **Energy closeness:** Calculate how close the song's energy level is to the user's target. If they match perfectly, add +2.0 points. If they're off by 0.5 on a 0-1 scale, add +1.0 point. If they're completely different, add ~0.0 points.

**Final ranking:**  
Add up all three scores and sort songs from highest to lowest. Return the top 5.

**Why this approach?**  
It's simple to understand and explain. You can point to a song and say, "It ranked #1 because it matched your genre AND mood AND had the right energy." That's easier than a black-box neural network.

---

## 4. Data  

**Dataset size:**  
18 songs total. Small enough to understand quickly; large enough to show diversity issues.

**Features used:**  
- `id`, `title`, `artist`: Identification.
- `genre`: Categorical (pop, lofi, rock, ambient, jazz, etc.)—15 unique genres, with lofi appearing 3 times (most frequent).
- `mood`: Categorical (chill, happy, intense, focused, etc.)—14 unique moods, with chill appearing 3 times.
- `energy`: Continuous (0.22 to 0.97 on a 0-1 scale).
- Additional features available but *not used*: `tempo_bpm`, `valence`, `danceability`, `acousticness`.

**Data limitations:**  
- Only 18 songs means users with niche tastes will see the same songs repeatedly (e.g., only 2 pop songs exist).
- Energy range is 0.22–0.97; requests for energy >0.97 won't be rewarded fairly.
- Some genre-mood pairs don't exist (e.g., no "sad + high-energy" pop song), so conflicting preferences can't be satisfied.
- No data on artist preference, lyrics, or subjective quality.

---

## 5. Strengths  

**Works well for:**  
- Users with clear, conventional tastes (e.g., "I want lofi + chill") where songs matching those exact labels exist.
- Users who care deeply about energy level; the energy-closeness formula does a good job of finding songs near their target.
- Categorical preference matching: If you want rock + intense, the system will find rock + intense songs and rank them highest.

**Good behavior observed:**  
- "High-Energy Pop" and "Chill Lofi" profiles produced intuitive results—opposite energy preferences led to completely different top 5 lists.
- The system is *stable*: changing weights (genre ÷2, energy ×2) didn't flip the winners, just adjusted margins. This shows the scoring isn't fragile.
- Edge cases don't crash or produce nonsense; the system degrades gracefully (e.g., "Impossible Energy" just relies on genre/mood when energy is out of range).

---

## 6. Limitations and Bias 

One weakness I observed is that the scoring can create a filter bubble around exact `genre` and `mood` matches, because those checks are strict equality instead of similarity-based matching. During the weight-shift experiment, changing genre and energy weights mostly changed score margins but often kept the same top songs, which suggests the model can become sticky around a small set of recurring candidates. The system is also sensitive to unrealistic user inputs: if `target_energy` is outside the dataset range (about 0.22 to 0.97), energy similarity collapses toward 0 for many songs, so ranking is driven by whichever exact tags happen to match. This can under-serve users with mixed or ambiguous tastes, since near-miss songs are not rewarded unless they match the exact label text.

---

## 7. Evaluation  

**Tested Profiles:**
I created six distinct user profiles: three realistic baselines ("High-Energy Pop," "Chill Lofi," "Deep Intense Rock") and three edge cases ("Conflict: Hyper + Sad," "No Genre/Mood [Energy Only]," "Impossible Energy [Out of Range]").

**What I Looked For:**
1. Whether genre and mood matches correctly prioritize songs (e.g., lofi + focused should return "Focus Flow").
2. How energy closeness affects rankings when genre/mood don't fully align.
3. Whether edge-case profiles degrade gracefully or produce nonsensical results.

**What Surprised Me:**
The weight-shift experiment (doubling energy, halving genre) did *not* dramatically change the top rankings—mostly just adjusted scores. This revealed that the scoring is relatively stable across different preference mixes, but also suggests that the dataset is small enough that genre/mood filters are already doing most of the work. Additionally, the "Impossible Energy" profile (target_energy=1.5) gracefully fell back to pure genre/mood matching, which was good defensive behavior, but also highlighted how the system can hide energy mismatches when the input is out of bounds.

**Comparisons Run:**
- Original weights vs. weight-shifted (genre ÷2, energy ×2): same top songs, different margins.
- "Chill Lofi" vs. "High-Energy Pop": completely different top 5, as expected (lofi + low energy vs. pop + high energy).
- Edge cases like "Conflict: Hyper + Sad" showed that high energy trumps conflicting mood preferences because the dataset has no strong "sad + high-energy" matching songs.

---

## 8. Future Work  

**To improve MoodMatch, I would:**

1. **Add similarity-based matching for genre/mood.**  
   Currently, "indie pop" ≠ "pop" (strict equality). A real system should recognize that indie pop is *close to* pop. Use string similarity or a genre/mood ontology ("tree" of music categories) to reward near-matches.

2. **Expand the dataset.**  
   18 songs is too small. With hundreds or thousands of songs, we'd have more variety per user preference and could offer genuine diversity in top-5 lists instead of seeing "Gym Hero" for every high-energy request.

3. **Add a diversity boost.**  
   Instead of purely sorting by score, add a small penalty for songs that are too similar to the #1 result (same artist, same mood, same energy). This way, if the top 5 are all "chill lofi," we'd mix in one "relaxed jazz" for variety.

4. **Validate user input and warn about conflicts.**  
   If a user asks for "high energy + sad mood," the system should flag this as contradictory (because sad ≠ happy, and high energy usually pairs with happy). Warn the user or suggest alternatives.

5. **Use additional features (valence, danceability, acousticness).**  
   Currently unused. These could help distinguish between two "pop" songs or add more nuance to scoring.

---

## 9. Personal Reflection  

**What I learned:**  
Building a recommender from scratch made me realize how much of the "magic" is just careful feature selection and weight tuning. The scoring logic is simple, but small choices—like making genre +1.0 instead of +2.0—can shift behavior significantly. I also learned that **simplicity is a feature**: a user can understand why MoodMatch recommends a song, whereas a deep neural network is a black box.

**What surprised me:**  
The weight-shift experiment was the biggest surprise. I expected that doubling energy importance would dramatically change rankings, but it mostly just changed score margins. This told me the dataset is so small and the preference matches so deterministic that you can't really "trick" the system with different weights—the labels themselves are doing all the filtering. In a real dataset with millions of songs, weight changes would probably matter much more.

**How this changed my thinking:**  
When I use Spotify or Apple Music, I now notice that they probably have much more sophisticated systems (neural nets, collaborative filtering, listening history) to handle the ambiguity and diversity I discovered. They also have millions of songs, so they don't hit the "filter bubble" problem I found. But I also suspect they face the *same* limitation: if you ask for something contradictory (sad + high-energy), their system probably struggles too, or they fall back on popularity and other signals. This experience made me more skeptical of what "AI" can do—it's powerful, but it's also just applied statistics and good data engineering.

