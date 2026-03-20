'''''''''
from langchain_openai import OpenAIEmbeddings      #OpenAI
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Get API key
api_key = os.getenv("OPENAI_API_KEY")

# Initialize embeddings
embeddings = OpenAIEmbeddings(api_key=api_key)

# Sample text
text = "My self Kumaresan working a Digital marketer"

# Generate embedding
vector = embeddings.embed_query(text)

# Print first 5 values
print(vector[:5])
'''

from langchain_community.embeddings import HuggingFaceEmbeddings   #Hugging Face Embedding

# Initialize model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Sample text
text = "My self Kumaresan working a Digital marketer"

# Generate embedding
vector = embeddings.embed_query(text)

# Print first 5 values
print("Embedding (first 5 values):", vector[:5])
print("Vector length:", len(vector))