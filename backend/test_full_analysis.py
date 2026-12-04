from parent_retriever import index_contract_clauses
from rag_pipeline import analyze_clause


# Sample contract clause
clauses = [
    {
        "clause_id": "CLAUSE-001",
        "heading": "Payment Terms",
        "text": """
        The customer shall pay all invoices within 60 days.
        Delayed payments will attract interest at 2.5% per month.
        """,
        "page_start": 1,
        "page_end": 1
    }
]


# Index contract clauses
index_contract_clauses(clauses)


# Analyze the clause
result = analyze_clause(clauses[0])


# Display Gemini analysis
print("\n========== GEMINI ANALYSIS ==========")
print(result["llm_analysis"].model_dump_json(indent=2))


# Display individual policy scores
print("\n========== POLICY ASSESSMENTS ==========")

for policy in result["policy_assessments"]:
    print("\nRule ID:", policy["rule_id"])
    print("Severity:", policy["severity"])
    print("Similarity:", policy["similarity_score"])
    print("Deviation:", policy["deviation_score"], "%")
    print("Risk:", policy["risk_level"])


# Display overall risk
print("\n========== OVERALL RISK ==========")
print(result["overall_scoring_risk"])