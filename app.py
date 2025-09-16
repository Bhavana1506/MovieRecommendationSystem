import os
import pickle
import streamlit as st
import requests


def fetch_poster(movie_id: int) -> str | None:
    api_key = os.getenv('TMDB_API_KEY', '8265bd1679663a7ea12ac168da84d2e8')
    url = "https://api.themoviedb.org/3/movie/{}?api_key={}&language=en-US".format(movie_id, api_key)
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        return None

    poster_path = data.get('poster_path')
    if not poster_path:
        return None
    return "https://image.tmdb.org/t/p/w500/" + poster_path


def recommend(movie: str):
    if 'title' not in movies.columns:
        return [], []

    matching_indexes = movies[movies['title'] == movie].index
    if len(matching_indexes) == 0:
        return [], []

    index = matching_indexes[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    recommended_movie_names = []
    recommended_movie_posters = []

    for i in distances[1:6]:
        movie_id = getattr(movies.iloc[i[0]], 'movie_id', None)
        title = getattr(movies.iloc[i[0]], 'title', None)
        if title is None:
            continue
        poster_url = fetch_poster(movie_id) if movie_id is not None else None
        recommended_movie_names.append(title)
        recommended_movie_posters.append(poster_url)

    return recommended_movie_names, recommended_movie_posters


st.header('Movie Recommender System')

try:
    movies = pickle.load(open('movie_list.pkl', 'rb'))
    similarity = pickle.load(open('similarity.pkl', 'rb'))
except FileNotFoundError as e:
    st.error('Required data files not found: {}'.format(str(e)))
    st.stop()
except Exception as e:
    st.error('Failed to load data: {}'.format(str(e)))
    st.stop()

movie_list = movies['title'].values if 'title' in movies.columns else []
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    names, posters = recommend(selected_movie)

    if len(names) == 0:
        st.warning('No recommendations available for the selected movie.')
    else:
        num_items = min(5, len(names))
        columns = st.columns(num_items)
        for idx in range(num_items):
            with columns[idx]:
                st.text(names[idx])
                if posters[idx]:
                    st.image(posters[idx])
                else:
                    st.caption('Poster not available')





