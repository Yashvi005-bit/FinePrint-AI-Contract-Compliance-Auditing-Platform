from parent_retriever import index_contract_clauses
from rag_pipeline import retrieve_context_for_clause


# Sample contract clauses
clauses = [
    {
        "clause_id": "PAY-TEST-001",
        "heading": "PAYMENT TERMS",
        "text": """
        The customer shall pay all invoices within 60 days
        of receiving the invoice. Delayed payments will
        attract interest at 2.5% per month.
        """,
        "page_start": 1,
        "page_end": 1
    },
    {
        "clause_id": "TER-TEST-001",
        "heading": "TERMINATION",
        "text": """
        Either party may terminate this agreement by giving
        15 days written notice.
        """,
        "page_start": 2,
        "page_end": 2
    },
    {
        "clause_id": "LIA-TEST-001",
        "heading": "LIMITATION OF LIABILITY",
        "text": """
        The vendor's total liability shall not exceed
        the fees paid during the preceding six months.
        """,
        "page_start": 3,
        "page_end": 3
    }
]


index_contract_clauses(clauses)


selected_clause = clauses[0]


# Step 3: Retrieve context
context = retrieve_context_for_clause(selected_clause)


# Step 4: Display retrieved results
print("\n========== CURRENT CLAUSE ==========")
print(context["current_clause"]["text"])

print("\n========== RELEVANT POLICIES ==========")

for policy in context["relevant_policies"]:
    print("\nRule ID:", policy.metadata.get("rule_id"))
    print("Policy:", policy.page_content)

print("\n========== RELATED CONTRACT CLAUSES ==========")

for clause in context["related_contract_clauses"]:
    print("\nHeading:", clause.metadata.get("heading"))
    print("Content:", clause.page_content)