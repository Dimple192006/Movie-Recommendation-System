import streamlit as st
import pickle
import pandas as pd
import requests
import os

import gdown

if not os.path.exists("similarity.pkl"):
    file_id = "1mQvrmjrXXx0K6CL45ExBYOxf0dWlDtWb"

    url = f"https://drive.google.com/uc?id={file_id}"

    gdown.download(
        url,
        "similarity.pkl",
        quiet=False
    )
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv('TMDB_API_KEY')


movie_dict=pickle.load(open("movies_dict.pkl","rb"))
movies=pd.DataFrame(movie_dict)
similarity=pickle.load(open('similarity.pkl','rb'))
def fetch_poster(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    response = requests.get(
        url,
        params={"api_key": API_KEY},
        timeout=10
    )

    data = response.json()

    if response.status_code != 200:
        print("TMDB Error:", data)
        return None
    return "https://image.tmdb.org/t/p/w500/"+data['poster_path']

def recommend(movie):
    movie_index  = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommenended_movies=[]
    recommended_movies_posters=[]

    for i in movie_list:
        movie_id=movies.iloc[i[0]].id
        poster=fetch_poster(movie_id)
        recommenended_movies.append(movies.iloc[i[0]].title)
        # fetch poster from q1
        recommended_movies_posters.append(poster)


    return recommenended_movies,recommended_movies_posters

st.title('Movie Recommender System')


selected_movie_name = st.selectbox(
    "Select Your Movie",
    (movies['title'].values),
)

if st.button("Recommend"):
    names,posters=recommend(selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.image(posters[0])
        st.caption(names[0])


    with col2:
        st.image(posters[1])
        st.caption(names[1])

    with col3:
        st.image(posters[2])
        st.caption(names[2])

    with col4:
        st.image(posters[3])
        st.caption(names[3])

    with col5:
        st.image(posters[4])
        st.caption(names[4])
