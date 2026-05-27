from vectorstore.pinecone_setup import vector_store

def retrieve_documents(query, top_k=4):

    # Similarity search
    results = vector_store.similarity_search(
        query,
        k=top_k
    )

    return results
