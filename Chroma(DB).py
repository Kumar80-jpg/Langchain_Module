from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# -----------------------------
# STEP 1: Data (with prefix)
# -----------------------------
texts = [
    "passage: My self working as a digital marketer",
    "passage: Need to improve my career in IT",
    "passage: GenAI is very helpful to get new knowledge"
]

# -----------------------------
# STEP 2: Load BGE model
# -----------------------------
embedding = HuggingFaceEmbeddings(
    model_name="BAAI/bge-base-en-v1.5"
)

# -----------------------------
# STEP 3: Create DB
# -----------------------------
vectordb = Chroma.from_texts(
    texts=texts,
    embedding=embedding,
    persist_directory="my_chroma_db"
)

vectordb.persist()

print("✅ Chroma DB created")

# -----------------------------
# STEP 4: Retriever
# -----------------------------
retriever = vectordb.as_retriever(search_kwargs={"k": 2})

# -----------------------------
# STEP 5: Query (IMPORTANT)
# -----------------------------
query = "search query: Digital marketer"

docs = retriever.invoke(query)

# -----------------------------
# STEP 6: Output
# -----------------------------
for doc in docs:
    print(doc.page_content)