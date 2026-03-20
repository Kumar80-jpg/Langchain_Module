'''''
from langchain_community.document_loaders import PyPDFLoader  #Text Splitters

loader = PyPDFLoader("LLM.pdf")
full_text = loader.load()

print("Loaded pages:", len(full_text))

for doc in full_text:
    print(doc.page_content[:200])
'''
'''''
from langchain_community.document_loaders import PyPDFLoader   #Text Splitters with Chunks
from langchain_text_splitters import CharacterTextSplitter

loader = PyPDFLoader("LLM.pdf")
docs = loader.load()

text_splitter = CharacterTextSplitter.from_tiktoken_encoder(
    encoding_name="cl100k_base",
    chunk_size=100,
    chunk_overlap=20
)

chunks = text_splitter.split_documents(docs)

print("Total chunks:", len(chunks))

for chunk in chunks[:5]:
    print(chunk.page_content)
    print("-" * 40)
'''''

from langchain_community.document_loaders import PyPDFLoader         #Recursive Character TextSplitter
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Load PDF
loader = PyPDFLoader("LLM.pdf")
documents = loader.load()

print("Loaded pages:", len(documents))

# Create Recursive Splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,        # Bigger chunks (better context)
    chunk_overlap=50       # Overlap to retain meaning
)

# Split documents
chunks = text_splitter.split_documents(documents)

print("Total chunks:", len(chunks))

# Print sample output
for i, chunk in enumerate(chunks[:5]):
    print(f"\nChunk {i+1}:")
    print(chunk.page_content)
    print("-" * 50)