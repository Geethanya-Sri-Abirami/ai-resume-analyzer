from fastapi import FastAPI, UploadFile, File, Form
from utils.pdf_reader import extract_text_from_pdf
from scoring.scorer import compute_score
from scoring.sections import section_completeness
from nlp.extractor import extract_information
from nlp.jd_matcher import match_resume_to_jd
from nlp.grammar import grammar_score

app = FastAPI()

@app.post("/analyze_with_jd")
async def analyze_with_jd(
    file: UploadFile = File(...),
    jd_text: str = Form(None)
):
    pdf_bytes = await file.read()
    resume_text = extract_text_from_pdf(pdf_bytes)
    
    extracted_data = extract_information(resume_text)
    ats_score = compute_score(extracted_data)
    
    completeness = section_completeness(extracted_data)
    grammar = grammar_score(resume_text)

    jd_match_score = 0
    if jd_text:
        jd_match_score = match_resume_to_jd(resume_text, jd_text)

    return {
        "resume_text": resume_text,
        "extracted_data": extracted_data,
        "ats_score": ats_score,
        "section_completeness": completeness,
        "grammar": grammar,
        "job_match_score": jd_match_score
    }
