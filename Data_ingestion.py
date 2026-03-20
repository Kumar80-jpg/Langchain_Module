# Notepad_Content

from langchain_community.document_loaders import TextLoader

loader = TextLoader("notes.txt")
documents = loader.load()

print(documents)  # shows raw output

for doc in documents:
    print(doc.page_content)  # shows actual text

"""""""""
#PDF_Content

from langchain_community.document_loaders import PyPDFLoader

loader2 = PyPDFLoader("LLM.pdf")
pdf_docs = loader2.load()

print("PDF Loaded:", len(pdf_docs))

for doc in pdf_docs:
    print(doc.page_content)

#Website_Content

from langchain_community.document_loaders import WebBaseLoader

loader3 = WebBaseLoader(web_paths=["https://www.geeksforgeeks.org/artificial-intelligence/large-language-model-llm/"])

docs = loader3.load()

print("Number of documents:", len(docs))

for doc in docs:
    print(doc.page_content)


#Article_content

from langchain_community.document_loaders import ArxivLoader

loader4 = ArxivLoader(query="2309.14316")

pdf_docs = loader4.load()

print("Number of documents:", len(pdf_docs))

for doc in pdf_docs:
    print(doc.page_content)
    
    """
#Wikipedia_content

from langchain_community.document_loaders import WikipediaLoader
loader5 = WikipediaLoader(query="Ai With Digital Marketing", load_max_docs=1)
docs = loader5.load()

print("Number of documents:", len(docs))
for doc in docs:
    print(doc.page_content)