import streamlit as st
import pickle
import pandas as pd
import requests
import os
from dotenv import load_dotenv

load_dotenv()

# Set Streamlit page config at the very top (✅)
st.set_page_config(page_title="Movie Recommender", layout="wide")

# 🔑 Set your TMDb API key here
API_KEY = os.getenv("API_KEY")
# Load data
@st.cache_data()
def load_data():
    movies = pickle.load(open('movies.pkl', 'rb'))
    similarity = pickle.load(open('similarity.pkl', 'rb'))
    return movies, similarity

movies_df, similarity = load_data()

# Function to fetch poster from TMDb
def fetch_poster(movie_title):
    url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_title}"
    response = requests.get(url)
    data = response.json()
    if data['results']:
        poster_path = data['results'][0].get('poster_path')
        if poster_path:
            full_path = "https://image.tmdb.org/t/p/w500" + poster_path
            return full_path
    return "https://via.placeholder.com/500x750?text=No+Poster"

# Recommendation function
def recommend(movie):
    try:
        movie_index = movies_df[movies_df['title'] == movie].index[0]
        distances = similarity[movie_index]
        movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
        
        recommended_titles = []
        recommended_posters = []

        for i in movie_list:
            title = movies_df.iloc[i[0]].title
            poster = fetch_poster(title)
            recommended_titles.append(title)
            recommended_posters.append(poster)

        return recommended_titles, recommended_posters
    except:
        return ["Movie not found."], []

# Streamlit UI
st.title("🎬 Movie Recommender System with Posters")

selected_movie = st.selectbox("Select a movie you like:", movies_df['title'].values)

if st.button("Show Recommendations"):
    titles, posters = recommend(selected_movie)
    st.subheader("Top 5 Movies You Might Like:")

    cols = st.columns(5)
    for i in range(len(titles)):
        with cols[i]:
            st.image(posters[i], caption=titles[i], use_column_width=True)
