import streamlit as st
import pandas as pd
import json
import html

from generator import generate_headlines

st.set_page_config(
    page_title="Headline AI | Generator",
    page_icon="H",
    layout="wide"
)

st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}
.main-header {
    font-size: 38px;
    font-weight: 750;
    letter-spacing: -1.5px;
}
.subtitle {
    color: #9CA3AF;
    font-size: 16px;
    margin-bottom: 28px;
}
.section-heading {
    font-size: 23px;
    font-weight: 650;
    margin-top: 20px;
    margin-bottom: 12px;
}
.headline-card {
    background: #20242E;
    border: 1px solid #343B49;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 12px;
}
.rank {
    color: #A5B4FC;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 8px;
}
.headline-text {
    font-size: 16px;
    font-weight: 550;
    color: #F3F4F6;
    margin-bottom: 12px;
}
.score-label {
    color: #A5B4FC;
    font-weight: 650;
    font-size: 13px;
}
div.stButton > button[kind="primary"] {
    border-radius: 9px;
    height: 48px;
    font-weight: 650;
}
div[data-testid="stTextArea"] textarea {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown(
    '<div class="main-header">Headline AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your AI-powered assistant for creating clear, engaging and catchy headlines.</div>',
    unsafe_allow_html=True
)

st.divider()

# INPUT
st.markdown(
    '<div class="section-heading">Create Your Headlines</div>',
    unsafe_allow_html=True
)

input_type = st.radio(
    "Select input type",
    ["Article", "Topic"],
    horizontal=True
)

if input_type == "Article":
    content = st.text_area(
        "Article Content",
        height=220,
        placeholder="Paste your article here..."
    )
else:
    content = st.text_area(
        "Enter Your Topic",
        height=150,
        placeholder="Example: Impact of AI on Education"
    )

st.caption(
    "The AI will generate 10 headline suggestions and evaluate their clarity."
)

generate = st.button(
    "Generate 10 Headlines",
    type="primary",
    use_container_width=True
)

# GENERATION
if generate:
    if not content.strip():
        st.warning("Please enter an article or topic first.")
    else:
        st.session_state.pop("results", None)

        try:
            with st.spinner("Gemini is generating your headlines..."):
                results = generate_headlines(content)
                st.session_state["results"] = results

        except Exception as e:
            st.error(f"Generation failed: {e}")

# RESULTS
if "results" in st.session_state:

    results = st.session_state["results"]

    scores = [item["clarity_score"] for item in results]

    average = sum(scores) / len(scores)
    highest = max(scores)

    st.divider()

    st.markdown(
        '<div class="section-heading">Generated Headlines</div>',
        unsafe_allow_html=True
    )

    st.caption("Ranked from highest to lowest clarity score.")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Headlines", len(results))
    col2.metric("Average Clarity", f"{average:.1f}/10")
    col3.metric("Highest Clarity", f"{highest}/10")

    st.divider()

    st.markdown(
        '<div class="section-heading">Headline Suggestions</div>',
        unsafe_allow_html=True
    )

    for index, item in enumerate(results, start=1):

        headline = html.escape(item["headline"])
        score = item["clarity_score"]

        st.markdown(
            f"""
            <div class="headline-card">
                <div class="rank">RANK {index}</div>
                <div class="headline-text">{headline}</div>
                <div class="score-label">Clarity Score: {score}/10</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.progress(score / 10)

    # DOWNLOAD
    st.divider()

    st.markdown(
        '<div class="section-heading">Download Your Results</div>',
        unsafe_allow_html=True
    )

    df = pd.DataFrame(results)
    df.insert(0, "Rank", range(1, len(results) + 1))

    df = df.rename(columns={
        "headline": "Headline",
        "clarity_score": "Clarity Score"
    })

    json_data = json.dumps(
        results,
        indent=4,
        ensure_ascii=False
    )

    csv_data = df.to_csv(index=False).encode("utf-8")

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            "Download JSON",
            data=json_data,
            file_name="headlines.json",
            mime="application/json",
            use_container_width=True
        )

    with col2:
        st.download_button(
            "Download CSV",
            data=csv_data,
            file_name="headlines.csv",
            mime="text/csv",
            use_container_width=True
        )

    st.caption(
        "Clarity scores are AI-generated evaluations and should be treated as suggestions."
    )

# FOOTER
st.markdown("---")
st.caption("Headline AI | Powered by Google Gemini")

