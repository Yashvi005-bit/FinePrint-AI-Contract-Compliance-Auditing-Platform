from hybrid_retrivers import hybrid_retriever
from parent_retriever import retrieve_relevant_clauses
from llm import analyze_compliance
from scoring import (
    assess_clause_against_policies,
    calculate_overall_risk
)


def retrieve_context_for_clause(clause):

    clause_text = clause["text"]

    # 1. Retrieve relevant company policies using Hybrid RAG
    policy_results = hybrid_retriever.invoke(clause_text)

    # 2. Retrieve relevant contract clauses using Parent Document Retrieval
    contract_results = retrieve_relevant_clauses(clause_text)

    # 3. Exclude the current clause from related contract clauses
    related_clauses = [
        doc for doc in contract_results
        if doc.metadata.get("clause_id") != clause["clause_id"]
    ]

    return {
        "current_clause": clause,
        "relevant_policies": policy_results,
        "related_contract_clauses": related_clauses
    }


def analyze_clause(clause):

   
    context = retrieve_context_for_clause(clause)

    
    policies = context["relevant_policies"]

   
    scoring_results = assess_clause_against_policies(
        clause_text=clause["text"],
        policy_documents=policies
    )

  
    overall_scoring_risk = calculate_overall_risk(
        scoring_results
    )

   
    policy_text = "\n\n".join(
        [
            f"Rule ID: {doc.metadata.get('rule_id')}\n"
            f"{doc.page_content}"
            for doc in policies
        ]
    )

   
    related_text = "\n\n".join(
        [
            f"Heading: {doc.metadata.get('heading')}\n"
            f"Content: {doc.page_content}"
            for doc in context["related_contract_clauses"]
        ]
    )

    result = analyze_compliance(
        contract_clause=clause["text"],
        relevant_policies=policy_text,
        related_clauses=related_text
    )

  
    valid_rule_ids = {
        doc.metadata.get("rule_id")
        for doc in policies
    }

    if result.cited_rule_id not in valid_rule_ids:
        raise ValueError(
            f"Invalid policy reference: {result.cited_rule_id}"
        )

  
    return {
        "llm_analysis": result,
        "policy_assessments": scoring_results,
        "overall_scoring_risk": overall_scoring_risk
    }