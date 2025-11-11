import pickle
import fitz  # PyMuPDF for reading PDFs
from langchain.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.retrievers import BM25Retriever
from langchain.retrievers.ensemble import EnsembleRetriever
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import START, MessagesState, StateGraph

from langchain.globals import set_llm_cache
from langchain_community.cache import SQLiteCache

from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

# Set up the SQLite cache
set_llm_cache(SQLiteCache(database_path=".langchain.db"))

# Initialize the memory
memory = ConversationBufferMemory(memory_key="chat_history")


MiniLM_embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def chunk_text(text, chunk_size=256, overlap_size=100):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap_size  # overlap for better context retention
    return chunks

def extract_text_from_pdf(doc):
    text = ""
    for page_num in range(doc.page_count):
        page = doc.load_page(page_num)
        text += page.get_text("text")  # Extract plain text from each page
    return text

def read_financial_statement(file_path):
    # Open the PDF file using PyMuPDF
    doc = fitz.open(file_path)
    return doc

def main(file_path):

    
    # Step 1: Read the financial statement (PDF)
    doc = read_financial_statement(file_path)
    
    # Step 2: Extract text from the PDF
    extracted_text = extract_text_from_pdf(doc)
    
    # Step 3: Chunk the text into smaller sections
    chunks = chunk_text(extracted_text, chunk_size=256, overlap_size=100)  # Adjust chunk size for your document
    return chunks

#data= main(r"C:\Users\VasanthKumarK\Downloads\Consolidated and Standalone.pdf")
path=r"C:\Users\KumaranMrRemeshChemb\Documents\RAG\sample.pdf"
data= main(path)
from langchain_community.llms import Ollama
from langchain.llms import Ollama
llm = Ollama(model="llama3.1")


from langchain_core.documents import Document
page_no =1
docs=[]
for doc in data:
    
    document = Document(
    page_content=doc,
    metadata={"source": f"page_no{page_no}"}
    )
    page_no+=1
    docs.append(document)


MiniLM_embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
MiniLM_index = FAISS.from_documents(docs, MiniLM_embeddings)
ColBert_embeddings = HuggingFaceEmbeddings(model_name="colbert-ir/colbertv2.0")
ColBert_index = FAISS.from_documents(docs, ColBert_embeddings)
ColBert_retriever = ColBert_index.as_retriever()
MiniLM_retriever = MiniLM_index.as_retriever()

bm25 = BM25Retriever.from_documents(docs)

ensemble = EnsembleRetriever(retrievers=[MiniLM_retriever, ColBert_retriever, bm25], weights=[0.3, 0.3, 0.4])





# Define the prompt template
prompt_template = """
You are a helpful assistant. Based on the following documents, answer the query below.
Do not hallucinate.
Your task is to answer the following query based on the documents provided.
Please do not invent or provide information that is not present in the documents
If the user asks a question unrelated to the documents,
please clearly state that the topic is not related to the data
Documents:
{context}
Query: {input}
Answer:
"""

prompt = PromptTemplate(
    input_variables=["context", "input"],
    template=prompt_template
)

# Create a DocumentChain for processing the retrieved documents
combine_docs_chain = create_stuff_documents_chain(llm, prompt)

# Function to get the bot with memory
def get_bot():
    rag_chain = create_retrieval_chain(ensemble, combine_docs_chain)
    return rag_chain


llm =get_bot()
#conversation=ConversationChain(llm=llm,memory=memory)
user_input='what is project background'
response = llm.invoke({"input":user_input})["answer"]
print(response)

print("--------------------------------------------")
user_input="who is prime mister of the India"
response = llm.invoke({"input":user_input})["answer"]
print(response)
print("-------------------------------------------")