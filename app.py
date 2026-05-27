from loaders.pdf_loader import load_pdf
from splitters.text_splitter import split_documents
from vectorstore.pinecone_setup import vector_store
from retrieval.retriever import retrieve_documents
from prompts.rag_prompt import build_prompt
from llm.ollama_llm import llm

# STEP 1: Load PDF
documents = load_pdf(
    "data/aws_lambda_core_concepts_rag.pdf"
)

print(f"Loaded {len(documents)} pages")

# STEP 2: Split into chunks
all_splits = split_documents(documents)

print(f"Created {len(all_splits)} chunks")

# STEP 3: Store embeddings in Pinecone
document_ids = vector_store.add_documents(
    documents=all_splits
)

print("Documents stored in Pinecone")

# STEP 4: User query
query = "What is AWS Lambda?"

# STEP 5: Retrieve documents
results = retrieve_documents(query)

# STEP 6: Build context
context = "\n\n".join([
    doc.page_content for doc in results
])

# STEP 7: Create prompt
prompt = build_prompt(context, query)

# STEP 8: Generate answer
response = llm.invoke(prompt)

print("\n===== ANSWER =====\n")

print(response)
