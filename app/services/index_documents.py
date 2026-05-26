import json

from app.services.chunker import chunk_text
from app.services.embedding_service import generate_embedding
from app.vectorstore.chroma_store import add_document

with open("docs.json", "r") as file:
    docs = json.load(file)

for doc in docs:

    chunks = chunk_text(doc["content"])

    for index, chunk in enumerate(chunks):

        embedding = generate_embedding(chunk)

        add_document(
            f"{doc['title']}_{index}",
            embedding,
            chunk
        )

print("Documents indexed")