import streamlit as st
import requests
import json

BACKEND_URL = "http://127.0.0.1:8000"  # your backend URL

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("📄 AI Resume Analyzer (ATS + NLP)")
st.write("Upload your resume and get ATS score, grammar score, skill extraction and JD match score.")


# --- Upload Section ---
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

jd_text = st.text_area("Paste Job Description (Optional)", height=200)

analyze_btn = st.button("Analyze Resume")


if analyze_btn:
    if not uploaded_file:
        st.error("Please upload a PDF resume.")
    else:
        with st.spinner("Analyzing resume..."):
            files = {"file": uploaded_file.getvalue()}
            data = {"jd_text": jd_text}

            response = requests.post(
                f"{BACKEND_URL}/analyze_with_jd",
                files={"file": uploaded_file},
                data={"jd_text": jd_text}
            )

            if response.status_code == 200:
                result = response.json()

                st.subheader("📘 Extracted Information")
                st.json(result["extracted_data"])

                st.subheader("🎯 ATS Score")
                st.progress(result["ats_score"] / 100)
                st.write(f"**ATS Score:** {result['ats_score']} / 100")

                st.subheader("📊 Section Completeness Score")
                st.progress(result["section_completeness"] / 100)
                st.write(f"**Completeness:** {result['section_completeness']} / 100")

                st.subheader("✍️ Grammar Analysis")
                st.write(f"**Errors:** {result['grammar']['errors']}")
                st.progress(result["grammar"]["grammar_score"] / 100)
                st.write(f"**Grammar Score:** {result['grammar']['grammar_score']} / 100")

                if jd_text:
                    st.subheader("🧩 Job Description Match Score")
                    st.progress(result["job_match_score"] / 100)
                    st.write(f"**JD Match Score:** {result['job_match_score']} / 100")

            else:
                st.error("Error analyzing resume. Check backend logs.")
