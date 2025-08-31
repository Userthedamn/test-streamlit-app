import streamlit as st
import requests

st.title("alien")
st.write("aliens are real?")
st.audio("Recording.m4a")
st.sidebar.title("SIDEBAR?")
st.sidebar.write("this is not a side bar")
if st.button("hey click me"):
    st.write("Why did you click me")
    if st.button("Uh beacuase u said"):
        st.write("No i didn't")
    elif st.button("Sorry for disturbing bye"):
        st.write("Good ridence")
if st.sidebar.button("Hey wanna gift to light ur mood up", type = "primary"):
    response = requests.get("https://www.yomama-jokes.com/api/v1/jokes/random/")
    roast = response.json().get("joke", "no gift found")
    st.sidebar.write(roast)