from langchain_classic.retrievers import ParentDocumentRetriever

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.stores import InMemoryStore

from langchain_chroma import Chroma

from vector_store import embedding


child_vectorstore = Chroma(
    collection_name="contract_child_chunks",
    embedding_function=embedding,
    persist_directory="./contract_chunks_db"
)


parent_store = InMemoryStore()



child_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)


# Initialize Parent Document Retriever
parent_retriever = ParentDocumentRetriever(
    vectorstore=child_vectorstore,
    docstore=parent_store,
    child_splitter=child_splitter
)


def index_contract_clauses(clauses):

    from langchain_core.documents import Document

    parent_documents = []

    for clause in clauses:

        document = Document(
            page_content=clause["text"],
            metadata={
                "clause_id": clause["clause_id"],
                "heading": clause["heading"],
                "page_start": clause["page_start"],
                "page_end": clause["page_end"]
            }
        )

        parent_documents.append(document)

    parent_retriever.add_documents(parent_documents)

    print("Contract clauses indexed successfully!")


def retrieve_relevant_clauses(query):

    results = parent_retriever.invoke(query)

    return results