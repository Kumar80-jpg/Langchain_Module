from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Load embeddings
embedding = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Load FAISS DB
vectorstore = FAISS.load_local(
    "My_first_Vectordb",
    embedding,
    allow_dangerous_deserialization=True
)

# Create retriever
retriever = vectorstore.as_retriever()

# Query
query = "Digital marketer?"

# NEW method
docs = retriever.invoke(query)

# Print results
for doc in docs:
    print(doc.page_content)