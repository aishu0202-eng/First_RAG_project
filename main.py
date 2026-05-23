from utils.pdf_loader import load_pdf
from utils.chunking import split_documents
from utils.vector_store import create_vector_store
from utils.retriever import retrieve_documents
from utils.prompt import build_prompt
from utils.llm import load_llm

print("\nLoading PDF...\n")

documents = load_pdf("data/resume.pdf")

print("Splitting into chunks...\n")

chunks = split_documents(documents)

print("Creating vector database...\n")

vector_store = create_vector_store(chunks)

print("\nVector database created successfully!\n")

# Load LLM
llm = load_llm()

# User question
query = "What interview questions can be asked from this resume?"

print(f"\nQUESTION:\n{query}")

# Retrieve relevant chunks
retrieved_docs = retrieve_documents(
    vector_store,
    query
)

# Build prompt
prompt = build_prompt(
    query,
    retrieved_docs
)

print("\nGenerating answer...\n")

# Generate answer
response = llm.invoke(prompt)

print("\nFINAL ANSWER:\n")

print(response.content)