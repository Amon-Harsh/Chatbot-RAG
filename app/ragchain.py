import os
import warnings
import markdown
from langchain_community.vectorstores.faiss import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain_core.documents import Document
from dotenv import load_dotenv

warnings.filterwarnings("ignore")
load_dotenv()

VECTOR_STORE_PATH = "vectorstore_gemini"
NOTES_PATH = "notes"
LLM_MODEL = "gemini-1.5-flash-latest"

# Global variables to store the RAG chain
rag_chain = None
is_initialized = False

def setup_api_key():
    if not os.getenv("GOOGLE_API_KEY"):
        raise ValueError("GOOGLE_API_KEY not found. Please check your .env file")
    return True


def create_or_load_vector_store():
    """Creates or loads the vector store."""
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    
    if os.path.exists(VECTOR_STORE_PATH):
        return FAISS.load_local(VECTOR_STORE_PATH, embeddings, allow_dangerous_deserialization=True)
    
    loader = DirectoryLoader(NOTES_PATH, glob="**/*.txt")
    docs = loader.load()
    
    if not docs:
        dummy_doc = [Document(page_content="This is a placeholder. Add your own notes.")]
        return FAISS.from_documents(dummy_doc, embeddings)
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    split_docs = text_splitter.split_documents(docs)
    vector_store = FAISS.from_documents(split_docs, embeddings)
    vector_store.save_local(VECTOR_STORE_PATH)
    return vector_store

def create_rag_chain(vector_store):
    """Creates the RAG chain using Google Gemini."""
    llm = ChatGoogleGenerativeAI(model=LLM_MODEL, temperature=0.7, convert_system_message_to_human=True)
    
    prompt = ChatPromptTemplate.from_template("""
Use the following context to answer the user's question as helpfully and accurately as possible.
If the answer isn't directly in the context, feel free to suggest ideas or related insights.
Format your response with proper line breaks and use markdown formatting where appropriate.
Use bullet points or numbered lists when listing items.

Context:
{context}

Question: {input}
""")
    
    document_chain = create_stuff_documents_chain(llm, prompt)
    retriever = vector_store.as_retriever()
    retrieval_chain = create_retrieval_chain(retriever, document_chain)
    return retrieval_chain

def process_markdown(text):
    """Convert markdown text to HTML."""
    md = markdown.Markdown(extensions=['nl2br', 'tables', 'fenced_code'])
    return md.convert(text)

def initialize_chatbot():
    """Initialize the chatbot components."""
    global rag_chain, is_initialized
    try:
        setup_api_key()
        vector_store = create_or_load_vector_store()
        rag_chain = create_rag_chain(vector_store)
        is_initialized = True
        return True
    except Exception as e:
        print(f"Initialization error: {e}")
        return False
