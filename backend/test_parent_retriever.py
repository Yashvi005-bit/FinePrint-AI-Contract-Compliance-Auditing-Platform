from backend.parent_retriever import (
    index_contract_clauses,
    retrieve_relevant_clauses
)

# Sample contract clauses
clauses = [
    {
        "clause_id": "PAY-TEST-001",
        "heading": "PAYMENT TERMS",
        "text": """
        The customer shall pay all invoices within 60 days
        of receiving the invoice. Any delayed payment will
        attract interest at the rate of 2.5% per month.
        """,
        "page_start": 1,
        "page_end": 1
    },
    {
        "clause_id": "TER-TEST-001",
        "heading": "TERMINATION",
        "text": """
        Either party may terminate this agreement by providing
        15 days written notice to the other party.
        """,
        "page_start": 2,
        "page_end": 2
    },
    {
        "clause_id": "LIA-TEST-001",
        "heading": "LIMITATION OF LIABILITY",
        "text": """
        The total liability of the vendor shall not exceed
        the fees paid during the preceding six months.
        """,
        "page_start": 3,
        "page_end": 3
    }
]

# Step 1: Index the contract clauses
index_contract_clauses(clauses)

# Step 2: Search for relevant clauses
query = "What interest rate can the vendor charge for delayed payments?"

results = retrieve_relevant_clauses(query)

# Step 3: Display retrieved parent documents
print("\nRelevant Clauses:")

for result in results:
    print("\nHeading:", result.metadata["heading"])
    print("Clause ID:", result.metadata["clause_id"])
    print("Page:", result.metadata["page_start"])
    print("Content:", result.page_content)