from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

def remove_duplicates(texts, threshold=0.90):

    embeddings = model.encode(texts)

    unique_texts = []

    used = set()

    for i in range(len(texts)):

        if i in used:
            continue

        unique_texts.append(texts[i])

        for j in range(i + 1, len(texts)):

            similarity = cosine_similarity(
                [embeddings[i]],
                [embeddings[j]]
            )[0][0]

            if similarity > threshold:
                used.add(j)

    return unique_texts