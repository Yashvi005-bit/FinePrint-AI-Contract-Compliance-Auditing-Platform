from sklearn.metrics.pairwise import cosine_similarity
from vector_store import embedding


def calculate_similarity(clause_text, policy_text):

    # Generate embeddings using LangChain
    clause_embedding = embedding.embed_query(clause_text)
    policy_embedding = embedding.embed_query(policy_text)

    # Calculate cosine similarity
    similarity = cosine_similarity(
        [clause_embedding],
        [policy_embedding]
    )[0][0]

    return float(similarity)


def calculate_deviation(similarity):

    deviation = (1 - similarity) * 100

    return round(float(deviation), 2)


def determine_risk(deviation_score, policy_severity):

    if policy_severity == "High":
        if deviation_score >= 20:
            return "High"
        return "Medium"

    elif policy_severity == "Medium":
        if deviation_score >= 40:
            return "High"
        elif deviation_score >= 20:
            return "Medium"
        return "Low"

    elif policy_severity == "Low":
        if deviation_score >= 60:
            return "High"
        elif deviation_score >= 30:
            return "Medium"
        return "Low"

    return "Medium"


def assess_clause_against_policies(clause_text, policy_documents):

    assessments = []

    for policy in policy_documents:

        standard_wording = policy.metadata["standard_wording"]

        similarity = calculate_similarity(
            clause_text,
            standard_wording
        )

        deviation = calculate_deviation(similarity)

        severity = policy.metadata["severity"]

        risk = determine_risk(deviation, severity)

        assessments.append({
            "rule_id": policy.metadata["rule_id"],
            "policy_title": policy.metadata["policy_title"],
            "severity": severity,
            "similarity_score": round(similarity, 4),
            "deviation_score": deviation,
            "risk_level": risk
        })

    return assessments


    
def calculate_overall_risk(assessments):

    if not assessments:
        return "Low"

    risk_priority = {
        "Low": 1,
        "Medium": 2,
        "High": 3
    }

    overall_risk = max(
        assessments,
        key=lambda item: risk_priority.get(
            item["risk_level"], 0
        )
    )

    return overall_risk["risk_level"]