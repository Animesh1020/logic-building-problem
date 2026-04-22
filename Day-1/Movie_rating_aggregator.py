import pandas as pd

reviews = [
    {"movie": "Inception", "user": "alice", "rating": 9},
    {"movie": "Dune", "user": "bob", "rating": 8},
    {"movie": "Inception", "user": "bob", "rating": 7},
    {"movie": "Interstellar", "user": "alice", "rating": 10},
    {"movie": "Dune", "user": "charlie", "rating": 9},
    {"movie": "Interstellar", "user": "charlie", "rating": 8},
]

df = pd.DataFrame(reviews)

avg_ratings = df.groupby("movie")["rating"].mean().sort_values(ascending=True)

top_movie = avg_ratings.idxmax()

must_watch = avg_ratings[avg_ratings >= 8.5].sort_values(ascending=False).index.tolist()

user_favs = (
    df.sort_values("rating", ascending=False)
      .drop_duplicates("user")
      .set_index("user")["movie"]
      .to_dict()
)

print("avg_ratings :", avg_ratings.to_dict())
print("top_movie   :", top_movie)
print("must_watch  :", must_watch)
print("user_favs   :", user_favs)