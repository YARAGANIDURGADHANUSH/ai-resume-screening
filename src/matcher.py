from sentence_transformers import SentenceTransformer, util

# Load BERT model
model = SentenceTransformer('all-MiniLM-L6-v2')

def match_resumes(resumes, job_desc):
    # Convert text to embeddings
    resume_embeddings = model.encode(resumes, convert_to_tensor=True)
    job_embedding = model.encode(job_desc, convert_to_tensor=True)

    # Compute similarity scores
    scores = util.cos_sim(job_embedding, resume_embeddings)[0]

    return scores.cpu().numpy()