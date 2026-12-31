import streamlit as st

def apply_theme():
    st.markdown("""
    <style>
      .stApp { background: #f5f7fb; }
      .block-container { max-width: 1220px; padding-top: 2.2rem; padding-bottom: 3rem; }
      h1 { letter-spacing: -0.035em; color: #17233b; font-weight: 750; }
      h2, h3 { color: #243653; letter-spacing: -0.02em; }
      [data-testid="stMetric"] {
        background: #ffffff; border: 1px solid #e6ebf2; border-radius: 14px;
        padding: 16px 18px; box-shadow: 0 3px 14px rgba(30,50,80,.035);
      }
      div[data-testid="stForm"], div[data-testid="stExpander"] {
        border: 1px solid #e5eaf2; border-radius: 14px; background: #fff;
      }
      .stButton > button, .stDownloadButton > button {
        border-radius: 10px; font-weight: 600; min-height: 2.6rem;
      }
      [data-testid="stDataFrame"] { border: 1px solid #e7ebf1; border-radius: 12px; overflow: hidden; }
      .stCaption { color: #68758a; }
    </style>
    """, unsafe_allow_html=True)
