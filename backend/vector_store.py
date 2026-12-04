from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from policy_loader import load_policies


embedding = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

docs = load_policies()

vector_store = Chroma(
    embedding_function=embedding,
    persist_directory="./chroma_db",
    collection_name="company_policies"
)


