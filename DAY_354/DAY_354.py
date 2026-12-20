import streamlit as st

st.set_page_config(
    page_title="DukePlace | Developer Platform",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="collapsed")

nav1, nav2, nav3, nav4, nav5 = st.columns(
    [2.5, 1, 1, 1, 1.5])

with nav1:
    st.title("💻 DukePlace")

with nav2:
    st.button("Explore", use_container_width=True)

with nav3:
    st.button("Community", use_container_width=True)

with nav4:
    st.button("About", use_container_width=True)

with nav5:
    st.button("Sign In", use_container_width=True)

st.divider()

st.write("YOUR SPACE. YOUR PROJECTS. YOUR COMMUNITY.")

st.title("Your ideas deserve a place to grow.")

st.write(
    "Build projects, discover new ideas, connect with "
    "developers and collaborate on things that matter.")

hero1, hero2 = st.columns(2)

with hero1:
    st.button("Get Started", type="primary")

with hero2:
    st.button("Explore Projects")

st.divider()

st.header("Everything developers need")

st.write(
    "A platform designed to help developers "
    "turn ideas into meaningful projects.")

feature1, feature2, feature3, feature4 = st.columns(4)

with feature1:
    st.subheader("🛠️ Build")
    st.write("Create and manage your development projects.")

with feature2:
    st.subheader("🔎 Discover")
    st.write("Explore projects and discover new technologies.")

with feature3:
    st.subheader("🤝 Collaborate")
    st.write("Work together and turn ideas into reality.")

with feature4:
    st.subheader("🌐 Connect")
    st.write("Meet developers and grow your network.")

st.divider()

st.header("Projects worth exploring")

st.write("Discover what developers are building.")

project1, project2, project3 = st.columns(3)

with project1:
    st.subheader("AI Assistant")
    st.write("An intelligent assistant built using Python.")
    st.caption("Python • AI • Machine Learning")
    st.button("View Project", key="project_1")

with project2:
    st.subheader("Developer Portfolio")
    st.write("A personal space to showcase development work.")
    st.caption("HTML • CSS • JavaScript")
    st.button("View Project", key="project_2")

with project3:
    st.subheader("Data Dashboard")
    st.write("Interactive analytics and data visualization.")
    st.caption("Python • Pandas • Streamlit")
    st.button("View Project", key="project_3")

st.divider()


st.header("Build better things together.")

st.write(
    "Great ideas grow when developers share knowledge, "
    "exchange feedback and collaborate.")

st.button("Join the Community", type="primary")

st.divider()


st.title("💻 DukePlace")

st.write("A place where developers build, share and collaborate.")

st.caption("© 2026 DukePlace. Built for developers.")
