"""
Marathi NLP Pipeline — Streamlit Demo App
Run: streamlit run app.py

Notebooks used:
  Notebook0.ipynb   → LID backbone + FullSentenceAnalyzer + MemeGenerator
  NotebookA           → Gold-label LID ablation results
  NotebookB           → Efficiency benchmark + error analysis
  NotebookC           → MultiSentenceAnalyzer (sent+emo arc + Plutchik compound)
"""

import streamlit as st

st.set_page_config(
    page_title="Marathi NLP Pipeline",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded",
)

PAGES = {
    "🏠  Home & Architecture":        "home",
    "🔤  Language ID (LID)":           "lid",
    "💬  Sentiment & Emotion":         "sentiment_emotion",
    "📝  Multi-Sentence Analysis":     "multi_sentence",
    "🎭  Caption Generator (Social)":  "caption_gen",
    "📊  Efficiency & Error Analysis": "efficiency",
    "🌀  Plutchik Dyads":              "plutchik",
    "📁  File Guide":                  "file_guide",
}


st.sidebar.title("Marathi NLP")
st.sidebar.caption("L3Cube research · TF-IDF + HuggingFace")
st.sidebar.markdown("---")
page_key = PAGES[st.sidebar.radio("Navigate", list(PAGES.keys()))]
st.sidebar.markdown("---")
st.sidebar.caption(
    "**Model files needed:**\n"
    "- `models/lid_backbone/` → from Notebook0\n"
    "- `models_c/multi_sent_analyzer_final.joblib` → from NotebookC\n"
    "- `HF_TOKEN` env var for HF models\n"
    "- `GROQ_API_KEY` for caption generator"
)

# Route
if page_key == "home":
    from pages import home; home.render()
elif page_key == "lid":
    from pages import lid; lid.render()
elif page_key == "sentiment_emotion":
    from pages import sentiment_emotion; sentiment_emotion.render()
elif page_key == "multi_sentence":
    from pages import multi_sentence; multi_sentence.render()
elif page_key == "caption_gen":
    from pages import caption_gen; caption_gen.render()
elif page_key == "efficiency":
    from pages import efficiency; efficiency.render()
elif page_key == "plutchik":
    from pages import plutchik; plutchik.render()
elif page_key == "file_guide":
    from pages import file_guide; file_guide.render()

# st.markdown("---")
# st.markdown("""
# <div class="warn-box">
# 💡 Run all 4 notebooks first to generate model files + output CSVs/PNGs, then launch this app.
# </div>""", unsafe_allow_html=True)
# st.markdown("---")
# st.markdown("#### File source legend")
# for k in ["7","A","B","C"]:
#     labels = {"7":"Notebook0.ipynb","A":"NotebookA — Gold LID",
#                 "B":"NotebookB — Efficiency","C":"NotebookC — Multi-Sent"}
#     st.markdown(f'{nb_badge(k)} {labels[k]}', unsafe_allow_html=True)ent"}
#     st.markdown(f'{nb_badge(k)} {labels[k]}', unsafe_allow_html=True)