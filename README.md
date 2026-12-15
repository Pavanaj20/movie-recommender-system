# 🎬 Movie Recommender System

A content-based recommender over 4,800 movies from the TMDB 5000 dataset.
**Live demo:** [movie-recommender-system-pavanaj.app](https://movie-recommender-system-pavanaj.streamlit.app)

![screenshot](Screenshot.png)

## How it works
Each movie is described by its plot overview, genres, keywords, top 3 cast and director.
The text is stemmed, converted to TF-IDF vectors (rare words like a director's name count more
than common ones), and compared with cosine similarity. The app computes one row of similarities
when you click, instead of storing a 4,800 x 4,800 matrix (~180 MB down to under 2 MB).

## How I tested it
There are no user ratings in this dataset, so I built a benchmark: 40 movie franchises (149 movies).
For each movie, Recall@5 is the share of its franchise relatives that appear in the top 5 recommendations.

| Approach | Recall@5 | Hit@5 |
|---|---|---|
| Count vectors (original) | 0.784 | 0.933 |
| TF-IDF | 0.933 | 0.987 |
| TF-IDF, genres x3 (used in the app) | **0.950** | 0.993 |
| TF-IDF, keywords x3 | 0.824 | 0.953 |
| TF-IDF, crew x3 | 0.886 | 0.980 |
| TF-IDF, cast x3 | 0.897 | 0.966 |

Findings: TF-IDF gave the big improvement. Up-weighting genres helped slightly; up-weighting
anything else made results worse.

## Bugs found and fixed
- Row labels and row positions were misaligned after dropping null rows, so about 45% of movies
  could show recommendations for the wrong movie. Fixed with `reset_index`.
- Merging on title duplicated rows and mixed up cast and crew for three repeated titles. Fixed by merging on movie id.

## Limitations
- The benchmark only measures franchise matching. Movies with no sequels (e.g. Avatar) get recommendations
  based on shared genres and keywords, and these can include loosely related titles.
- No user data, so no personalisation. The dataset ends around 2017.

## Run locally
```
pip install -r requirements.txt
streamlit run app.py
```
Data: [TMDB 5000 Movie Dataset on Kaggle](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) (needed only to re-run the notebook).
