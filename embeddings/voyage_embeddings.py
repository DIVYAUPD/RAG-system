import os
from dotenv import load_dotenv
from langchain_voyageai import VoyageAIEmbeddings

# Load environment variables
load_dotenv()

# Initialize Voyage embeddings
embeddings = VoyageAIEmbeddings(
    model="voyage-3-lite",
    voyage_api_key=os.getenv("VOYAGE_API_KEY")
)
