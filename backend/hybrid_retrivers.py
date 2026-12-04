from langchain_classic.retrievers import EnsembleRetriever
from langchain_community.retrievers import BM25Retriever

from policy_loader import load_policies
from vector_store import vector_store

docs = load_policies()

vector_retriever = vector_store.as_retriever(
     search_kwargs={"k": 3}
)

bm25_retriever = BM25Retriever.from_documents(docs)
bm25_retriever.k = 3



hybrid_retriever = EnsembleRetriever(
    retrievers=[
        vector_retriever,
        bm25_retriever
    ],
    weights=[0.5, 0.5],
    id_key="rule_id"
)



query = "What are the requirements for reporting a data breach?"

results = hybrid_retriever.invoke(query)

for document in results:
    print(document.metadata["rule_id"])
    print(document.page_content)
    print("-" * 50)
