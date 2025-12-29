import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="hf-inference",
    api_key=os.environ["HF_TOKEN"],
)

source_sentence = "That is a happy person"
other_sentences = [
    "That is a happy dog",
    "That is a very happy person",
    "Today is a sunny day"
]

result = client.sentence_similarity(
    source_sentence=source_sentence,
    other_sentences=other_sentences,
    model="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

print(result)

