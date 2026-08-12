import streamlit as st


# ----------------------------------------
# Apply Theme
# ----------------------------------------
def apply_theme(dark_mode):

    if dark_mode:

        st.markdown(
            """
            <style>

            .stApp{
                background-color:#121212;
                color:white;
            }

            h1,h2,h3,h4,h5,h6{
                color:white;
            }

            div[data-testid="stMetric"]{
                background:#1E1E1E;
                padding:15px;
                border-radius:12px;
                color:white;
            }

            div[data-testid="stDataFrame"]{
                background:#1E1E1E;
            }

            button{
                background:#4CAF50;
                color:white;
                border-radius:10px;
            }

            </style>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            """
            <style>

            .stApp{
                background-color:white;
                color:black;
            }

            h1,h2,h3,h4,h5,h6{
                color:#2E8B57;
            }

            div[data-testid="stMetric"]{
                background:#F5F5F5;
                padding:15px;
                border-radius:12px;
            }

            button{
                border-radius:10px;
            }

            </style>
            """,
            unsafe_allow_html=True
        )


# ----------------------------------------
# Theme Toggle
# ----------------------------------------
def theme_toggle():

    if "dark_mode" not in st.session_state:
        st.session_state.dark_mode = False

    dark = st.sidebar.toggle(
        "🌙 Dark Mode",
        value=st.session_state.dark_mode
    )

    st.session_state.dark_mode = dark

    apply_theme(dark)