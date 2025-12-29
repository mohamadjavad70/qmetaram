#!/usr/bin/env python3
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')

sentences = [
    "That is a happy dog",
    "That is a very happy person",
    "Today is a sunny day"
]

query = "That is a happy person"

embeddings = model.encode(sentences)
query_embedding = model.encode(query)

cos_scores = util.cos_sim(query_embedding, embeddings)

for sent, score in zip(sentences, cos_scores[0]):
    print(f"Sentence: {sent}  |  Similarity: {score.item():.4f}")

