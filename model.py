import pickle
from sklearn.metrics.pairwise import cosine_similarity

# Load data
movies = pickle.load(open("movies.pkl", "rb"))
embeddings = pickle.load(open("embeddings.pkl", "rb"))

similarity = cosine_similarity(embeddings)

def recommend(movie):
    movie = movie.lower()

    if movie not in movies["title"].str.lower().values:
        return ["Movie not found"]

    movie_index = movies[movies["title"].str.lower() == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    return [movies.iloc[i[0]].title for i in movies_list]