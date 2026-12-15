import streamlit as st
import pickle
import pandas as pd
from scipy import sparse
from sklearn.metrics.pairwise import cosine_similarity

movies_dict = pickle.load(open('movies.pkl', 'rb'))
vectors = sparse.load_npz('vectors.npz')
movies = pd.DataFrame(movies_dict)

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distance = cosine_similarity(vectors[movie_index], vectors).ravel()
    movies_list = sorted(list(enumerate(distance)),reverse=True,key=lambda x: x[1])[1 : 6]

    recommend_movies = []
    for idx, score in movies_list:
        row = movies.iloc[idx]
        recommend_movies.append((row.title, row.genres, score))
    return recommend_movies

st.title('Movie Recommender System')

selected_movie_name = st.selectbox('Which movie would you like to browse for', movies['title'].values)

# st.write(selected_movie_name)

if st.button('Recommend'):
    for title, genres, score in recommend(selected_movie_name):
        st.subheader(title)
        st.caption(", ".join(genres) + f" | Match: {score:.0%}")