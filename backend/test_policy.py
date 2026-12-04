from policy_loader import load_policies
from hybrid_retrivers import hybrid_retriever

documents = load_policies()

print("Total policies:", len(documents))

print("\nFirst Policy Content:")
print(documents[0].page_content)

print("\nFirst Policy Metadata:")
print(documents[0].metadata)




results = hybrid_retriever.invoke(
    "Payment within 60 days"
)

for doc in results:
    print("\nRule ID:", doc.metadata.get("rule_id"))
    print("Metadata:", doc.metadata)