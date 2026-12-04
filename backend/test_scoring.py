from scoring import calculate_similarity, calculate_deviation
from scoring import determine_risk



contract_clause = """
The customer shall pay all invoices within 60 days.
Delayed payments will attract interest at 2.5% per month.
"""

policy_text = """
Payments must be made within 30 days of receiving a valid invoice.
Late payment interest must not exceed 1% per month.
"""


similarity = calculate_similarity(
    contract_clause,
    policy_text
)



deviation = calculate_deviation(similarity)


# 3. Display results
print("========== SCORING RESULTS ==========")

print(f"Similarity Score: {similarity:.4f}")
print(f"Deviation Score: {deviation}%") 


print("\n========== RISK CLASSIFICATION ==========")

test_cases = [
    (25, "High"),
    (25, "Medium"),
    (25, "Low"),
    (65, "Medium"),
    (10, "High"),
]

for deviation, severity in test_cases:

    risk = determine_risk(deviation, severity)

    print(
        f"Deviation: {deviation}% | "
        f"Policy Severity: {severity} | "
        f"Final Risk: {risk}"
    )