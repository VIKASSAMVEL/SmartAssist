import os
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

# Initialize global vector store (in-memory for demo)
vector_store = None

def initialize_vector_store():
    global vector_store
    
    knowledge_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "knowledge")
    
    if not os.path.exists(knowledge_dir):
        os.makedirs(knowledge_dir)
        # Create dummy file if empty
        with open(os.path.join(knowledge_dir, "welcome.txt"), "w") as f:
            f.write("Welcome to SmartAssist. This is a sample knowledge base.")

    # Load documents
    loader = DirectoryLoader(knowledge_dir, glob="**/*.txt", loader_cls=TextLoader)
    documents = loader.load()
    
    if not documents:
        return

    # Split documents
    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
    texts = text_splitter.split_documents(documents)

    # Create embeddings and vector store
    embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_store = Chroma.from_documents(texts, embeddings)

def get_answer_from_knowledge_base(query: str):
    global vector_store
    if vector_store is None:
        initialize_vector_store()
    
    if vector_store is None:
        return "Knowledge base is empty.", []

    # Retrieve relevant documents
    docs = vector_store.similarity_search(query, k=2)
    
    # Simple generation mock (replace with actual LLM call later)
    context = "\n".join([doc.page_content for doc in docs])
    answer = f"Based on the knowledge base: {context[:200]}..." 
    sources = [doc.metadata['source'] for doc in docs]
    
    return answer, sources
