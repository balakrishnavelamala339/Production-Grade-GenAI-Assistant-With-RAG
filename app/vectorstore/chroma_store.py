import chromadb

client = chromadb.Client()

collection = client.create_collection("rag_docs")

def add_document(doc_id, embedding, text):

    collection.add(
        ids=[doc_id],
        embeddings=[embedding],
        documents=[text]
    )

def search_documents(query_embedding):

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2
    )

    return results