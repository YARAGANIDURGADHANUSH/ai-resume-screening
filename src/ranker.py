def rank_candidates(scores, resume_names):
    ranked = sorted(zip(resume_names, scores), key=lambda x: x[1], reverse=True)
    return ranked