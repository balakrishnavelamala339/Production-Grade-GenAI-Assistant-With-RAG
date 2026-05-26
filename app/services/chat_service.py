from app.services.embedding_service import generate_embedding
from app.vectorstore.chroma_store import search_documents

async def generate_reply(message):

    query_embedding = generate_embedding(message)

    results = search_documents(query_embedding)

    context = "\n".join(results["documents"][0])

    return context