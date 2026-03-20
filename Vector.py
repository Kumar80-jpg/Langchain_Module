from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Sample text
text = [
    "My self working as a digital marketer",
    "Need to improve my career in IT",
    "GenAI is very helpful to get new knowledge"
]

# Load embedding model
embedding_1 = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Create vector store
vectorstore = FAISS.from_texts(text, embedding_1)

# Save locally
vectorstore.save_local("My_first_Vectordb")

print("✅ Vector DB created successfully!")