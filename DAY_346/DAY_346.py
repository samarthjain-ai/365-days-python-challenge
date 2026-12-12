import streamlit as st

st.set_page_config(
    page_title="DukePlace",
    page_icon="💻",
    layout="wide")

navbar = st.container()

with navbar:

    col1, col2 = st.columns([2, 1])

    with col1:
        st.title("💻 DukePlace")

    with col2:
        st.button("Explore", use_container_width=True)

st.divider()

st.title("Your ideas deserve a place to grow.")

st.write(
    "Build projects, discover new ideas, "
    "connect with developers and collaborate.")

btn1, btn2 = st.columns(2)

with btn1:
    st.button("Get Started")

with btn2:
    st.button("Explore Projects")
