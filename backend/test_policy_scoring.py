from policy_loader import load_policies
from scoring import (
    assess_clause_against_policies,
    calculate_overall_risk
)
from scoring import assess_clause_against_policies


contract_clause = """
The customer shall pay all invoices within 60 days.
Delayed payments will attract interest at 2.5% per month.
"""

policies = load_policies()


payment_policies = [
    policy for policy in policies
    if policy.metadata["category"] == "Payment"
]


results = assess_clause_against_policies(
    contract_clause,
    payment_policies
)


for result in results:
    print("\n----------------------------")
    print("Rule ID:", result["rule_id"])
    print("Policy:", result["policy_title"])
    print("Severity:", result["severity"])
    print("Similarity:", result["similarity_score"])
    print("Deviation:", result["deviation_score"], "%")
    print("Risk:", result["risk_level"])


# Calculate overall clause risk
overall_risk = calculate_overall_risk(results)

print("\n============================")
print("OVERALL CLAUSE RISK:", overall_risk)
print("============================")