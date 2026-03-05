import streamlit as st
from model import recommend

st.title("🎬 Semantic Movie Recommender")

movie_input = st.text_input("Enter Movie Name")

if st.button("Recommend"):
    results = recommend(movie_input)

    st.subheader("Top 5 Recommendations:")
    for movie in results:
        st.write(movie)