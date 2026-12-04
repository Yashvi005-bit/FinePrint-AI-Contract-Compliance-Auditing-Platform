import json
from pathlib import Path

from langchain_core.documents import Document


POLICY_FILE = Path(__file__).parent / "policy" / "policy_playbook.json"


def load_policies():

    with open(POLICY_FILE, "r", encoding="utf-8") as file:
        policies = json.load(file)

    documents = []

    for policy in policies:

        # Convert policy information into searchable text
        content = f"""
        Policy Title: {policy['policy_title']}

        Category: {policy['category']}

        Standard Wording: {policy['standard_wording']}

        Rationale: {policy['rationale']}

        Fallback Position: {policy['fallback_position']}
        """

        # Store additional information as metadata
    
        metadata = {
    "rule_id": policy["rule_id"],
    "category": policy["category"],
    "jurisdiction": policy["jurisdiction"],
    "severity": policy["severity"],
    "policy_title": policy["policy_title"],
    "standard_wording": policy["standard_wording"]
}
        

        documents.append(
            Document(
                page_content=content.strip(),
                metadata=metadata
            )
        )

    return documents