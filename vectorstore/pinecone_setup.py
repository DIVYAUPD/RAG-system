import os
from dotenv import load_dotenv
from pinecone import Pinecone
from langchain_pinecone import PineconeVectorStore

from embeddings.voyage_embeddings import embeddings

# Load env variables
load_dotenv()

# Connect to Pinecone
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

# Access Pinecone index
index = pc.Index(os.getenv("PINECONE_INDEX"))

# Create vector store
vector_store = PineconeVectorStore(
    embedding=embeddings,
    index=index
)
