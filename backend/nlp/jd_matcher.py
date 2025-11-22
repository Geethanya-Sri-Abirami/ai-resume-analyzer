import torch
from nlp.embedding_model import get_embedding

def match_resume_to_jd(resume_text: str, jd_text: str):
    resume_emb = get_embedding(resume_text)
    jd_emb = get_embedding(jd_text)

    # Use PyTorch cosine similarity (safe and version-stable)
    score = torch.nn.functional.cosine_similarity(
        resume_emb, jd_emb, dim=0
    ).item()

    return round(score * 100, 2)
