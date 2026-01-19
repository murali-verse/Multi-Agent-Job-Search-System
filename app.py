import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from agents.job_fetch_agent import fetch_jobs
from services.resume_parser import (
    extract_text_from_pdf,
    extract_text_from_docx,
    clean_text
)

st.set_page_config(page_title="General Resume Job Matcher", layout="wide")

st.title("Resume-Driven AI Job Search")
st.caption("Domain-agnostic | Live Adzuna data")

uploaded_file = st.file_uploader(
    "Upload your resume (PDF or DOCX)",
    type=["pdf", "docx"]
)

def extract_keywords(text, top_k=5):
    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_features=50
    )

    tfidf = vectorizer.fit_transform([text])
    scores = zip(vectorizer.get_feature_names_out(), tfidf.toarray()[0])
    keywords = sorted(scores, key=lambda x: x[1], reverse=True)

    return " OR ".join([k for k, _ in keywords[:top_k]])

if uploaded_file:
    with st.spinner("Analyzing resume and matching jobs..."):

        if uploaded_file.type == "application/pdf":
            resume_text = extract_text_from_pdf(uploaded_file)
        else:
            resume_text = extract_text_from_docx(uploaded_file)

        resume_text = clean_text(resume_text)

        if not resume_text:
            st.error("Could not extract text from resume.")
        else:
            search_query = extract_keywords(resume_text)
            st.info(f"Search query: {search_query}")

            jobs = fetch_jobs(search_query)

            if not jobs:
                st.warning("No jobs found for this resume.")
            else:
                st.success(f"Found {len(jobs)} matching jobs")

                for job in jobs[:10]:
                    st.subheader(job["title"])
                    st.write("Company:", job["company"])
                    st.write("Location:", job["location"])
                    st.markdown(f"[Apply Here]({job['url']})")
                    st.divider()
