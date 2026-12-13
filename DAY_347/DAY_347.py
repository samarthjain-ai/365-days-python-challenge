import streamlit as st

st.set_page_config(
    page_title="DukePlace",
    page_icon="💻",
    layout="wide")

with st.container():

    col1, col2 = st.columns([3, 1])

    with col1:
        st.subheader("💻 DukePlace")

    with col2:
        st.button("Explore", use_container_width=True)

st.divider()

with st.container():

    st.write("THE DEVELOPER PLATFORM")

    st.title("Your ideas deserve a place to grow.")

    st.subheader("Build. Share. Collaborate.")

    st.write(
        "Discover projects, connect with developers, "
        "share your knowledge and turn ideas into reality.")

    btn1, btn2 = st.columns([1, 1])

    with btn1:
        st.button("Get Started 🚀", use_container_width=True)

    with btn2:
        st.button("Explore Projects", use_container_width=True)

st.divider()

st.title("Everything developers need")

st.write(
    "One platform to build projects, discover ideas "
    "and connect with the developer community.")

feature1, feature2, feature3, feature4 = st.columns(4)

with feature1:
    st.subheader("💻 Build")
    st.write("Create and showcase your projects.")

with feature2:
    st.subheader("🔍 Discover")
    st.write("Explore projects and find inspiration.")

with feature3:
    st.subheader("🤝 Collaborate")
    st.write("Work together with other developers.")

with feature4:
    st.subheader("🌐 Connect")
    st.write("Meet developers and grow your network.")

st.divider()
