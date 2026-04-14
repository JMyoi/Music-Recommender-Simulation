# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

Explain your design in plain language.

Some prompts to answer:

- What features does each `Song` use in your system
  - For example: genre, mood, energy, tempo
- What information does your `UserProfile` store
- How does your `Recommender` compute a score for each song
- How do you choose which songs to recommend

You can include a simple diagram or bullet list if helpful.

Real-world recommendation systems (like Spotify or YouTube) usually combine collaborative filtering (learning from what similar users play, skip, or like) with content-based signals (the attributes of each song), but my simulation prioritizes a simpler, explainable content-based approach. In this version, each Song uses features including genre, mood, energy, tempo_bpm, valence, danceability, and acousticness, while each UserProfile stores favorite_genre, favorite_mood, target_energy, and likes_acoustic. The recommender computes a weighted score for each song by giving strong points for genre and mood matches, then adding similarity points based on how close the song’s numeric features (especially energy) are to the user’s target values. After every song is scored, the system ranks songs from highest to lowest score and returns the top k recommendations as the final list.

Plan: Recommendation Logic Recipe
Use a weighted single-song score that combines exact category matches (genre, mood) with numeric similarity (energy closeness), then rank all songs by score and return top k. This keeps the system interpretable while still handling near-matches. For your dataset, a balanced strategy is usually strongest because it avoids over-relying on exact labels.

Steps
Define one-song score with exact genre/mood matches and energy closeness term.
Choose a weighting strategy (categorical-first, balanced, or energy-first) for your goal.
Normalize energy similarity with 1−∣energy−target_energy∣ so closer songs score higher.
Score every song in songs.csv with the same formula.
Rank by score descending, apply tie-breakers, and return top k.

Data Flow Map (Input → Process → Output)

![alt text](image.png)

This diagram matches the recommender flow: a single song enters the scoring step inside the loop, receives a score, gets added to the candidate list, and then competes in final ranking to determine whether it appears in the top `k` output.


---
Step 3 output: 
![alt text](image-1.png)

Phase 4: output for each profile's recommendations
![alt text](image-2.png)
![alt text](image-3.png)
![alt text](image-4.png)
![alt text](image-5.png)
![alt text](image-6.png)

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this


---

## 7. `model_card_template.md`

Combines reflection and model card framing from the Module 3 guidance. :contentReference[oaicite:2]{index=2}  

```markdown
# 🎧 Model Card - Music Recommender Simulation

## 1. Model Name

Give your recommender a name, for example:

> VibeFinder 1.0

---

## 2. Intended Use

- What is this system trying to do
- Who is it for

Example:

> This model suggests 3 to 5 songs from a small catalog based on a user's preferred genre, mood, and energy level. It is for classroom exploration only, not for real users.

---

## 3. How It Works (Short Explanation)

Describe your scoring logic in plain language.

- What features of each song does it consider
- What information about the user does it use
- How does it turn those into a number

Try to avoid code in this section, treat it like an explanation to a non programmer.

---

## 4. Data

Describe your dataset.

- How many songs are in `data/songs.csv`
- Did you add or remove any songs
- What kinds of genres or moods are represented
- Whose taste does this data mostly reflect

---

## 5. Strengths

Where does your recommender work well

You can think about:
- Situations where the top results "felt right"
- Particular user profiles it served well
- Simplicity or transparency benefits

---

## 6. Limitations and Bias

Where does your recommender struggle

Some prompts:
- Does it ignore some genres or moods
- Does it treat all users as if they have the same taste shape
- Is it biased toward high energy or one genre by default
- How could this be unfair if used in a real product

---

## 7. Evaluation

How did you check your system

Examples:
- You tried multiple user profiles and wrote down whether the results matched your expectations
- You compared your simulation to what a real app like Spotify or YouTube tends to recommend
- You wrote tests for your scoring logic

You do not need a numeric metric, but if you used one, explain what it measures.

---

## 8. Future Work

If you had more time, how would you improve this recommender

Examples:

- Add support for multiple users and "group vibe" recommendations
- Balance diversity of songs instead of always picking the closest match
- Use more features, like tempo ranges or lyric themes

---

## 9. Engineering Reflection

### Biggest Learning Moment

The weight-shift experiment was my pivotal moment. I hypothesized that doubling energy importance and halving genre weight would dramatically reshuffle the top rankings. But when I ran it, the same songs stayed at the top—only the score margins changed. This revealed something profound: **with a small, cleanly labeled dataset, the labels themselves (genre/mood tags) are doing nearly all the filtering work**. The weights just adjust margins between songs that already match well or don't match. In a massive real-world dataset with millions of songs, this would be completely different. This taught me that algorithmic choices matter most when you have high-dimensional data and ambiguity; with small, well-structured data, good labels beat clever math.

### How AI Tools Helped (and When I Verified)

Using an AI assistant to help with the weight-shift experiment was efficient—it quickly applied changes and reran tests. Where I had to be careful:
- **I verified math directly.** When the assistant modified the energy formula to `2.0 * similarity`, I manually checked that energy could still be non-negative (it can: similarity is always 0–1, so 2.0 × similarity is 0–2.0). ✓
- **I ran the tests myself.** The assistant showed tests passed, but I reran `PYTHONPATH=. pytest -q` to confirm it was real, not hallucinated output.
- **I compared outputs carefully.** When creating the six user profiles, I made sure the profiles I wanted (realistic + adversarial) matched what I actually wanted to test. I didn't just copy a suggested profile blindly.

The AI accelerated routine work (file edits, test execution) but I stayed in the loop for anything touching logic or interpretation.

### What Surprised Me About Simple Algorithms

The biggest surprise: **simplicity doesn't feel cheap, even when you know it's simple.** When MoodMatch recommended "Focus Flow" to the Chill Lofi user, it felt right—intuitive, justified, almost intelligent. But the system is just adding +1 for genre, +1 for mood, and up to +2 for energy closeness. No machine learning, no neural nets, no collaborative filtering. Just three if-statements and subtraction.

This taught me that **"feeling good" is different from "being sophisticated."** A user doesn't care about your algorithm; they care about whether the recommendation made sense. A transparent score (3.95 = +1.0 genre + 1.0 mood + 1.95 energy) is *more* trustworthy than a deep learning model that returns 0.92 confidence with no explanation. Real-world apps spend huge engineering effort to be interpretable precisely because humans need to believe the recommendation, not just accept it.

### What Would I Try Next

If I extended this project, I'd pursue three immediate directions:

1. **Similarity-based matching instead of strict equality.**  
   The hard-coded check `if song.genre == user_genre` misses "indie pop" when the user wants "pop." I'd build a genre/mood hierarchy or use string distance (Levenshtein, cosine similarity on embeddings) to reward near-matches. This would increase diversity and fairness.

2. **Add temporal/contextual features.**  
   I have unused features: `tempo_bpm`, `valence`, `danceability`, `acousticness`. A user might say, "I want something upbeat AND acoustic"—two conflicting signals I can't model now. I'd design a more sophisticated scoring system that can handle multiple continuous preferences and user-specified weights.

3. **Implement diversity re-ranking.**  
   Currently, if the top 5 candidates are all "chill lofi," they stay as the top 5. A production system would inject diversity: if the #2 and #3 recommendations are *too similar* to #1 (same artist, same mood, same energy band), demote them slightly and bubble up a different song. This prevents filter bubbles and exposes users to adjacent genres they might enjoy.

4. **Collaborative filtering layer (with more data).**  
   The biggest limitation: this system has no memory. It treats every user independently and doesn't learn from "people who like X also like Y." With even a modest user-song interaction matrix (user IDs + play counts or ratings), I could add a collaborative signal: "Users similar to you also liked this song."

5. **A/B testing framework.**  
   In production, I'd want to compare my recommender against baselines (random, popularity-based, a different weighting). I'd measure metrics like click-through rate, time spent on recommended songs, user diversity of recommendations, and serendipity (surprising but good finds). Right now, I only have intuitive manual testing.

### The Bigger Picture

This project made me genuinely skeptical of how much "AI" hype is justified. Real Spotify recommendations involve sophisticated systems: neural collaborative filtering, content-based embeddings, user session context, A/B testing, and feedback loops refined over years. But even those systems probably face the same fundamental challenges I found:
- **Conflicting preferences** are hard to resolve algorithmically.
- **Small datasets** create filter bubbles no matter how clever you are.
- **Out-of-distribution requests** (a user wants something nobody in the training data likes) reveal the limits of any data-driven system.

The honest take: algorithms are powerful for *ranking* among abundant options, but human judgment still matters for *understanding* what a user *really* wants when they can't articulate it, and for *designing fairness* into a system. An algorithm can't decide whether a filter bubble is a bug or a feature—that's a business and ethics decision.

---

