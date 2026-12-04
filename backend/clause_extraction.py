import re
import uuid


def extract_clauses(pages):

    full_text = ""

    # Combine pages while preserving page numbers
    for page in pages:
        full_text += (
            f"\n[PAGE:{page['page_number']}]\n"
            f"{page['text']}\n"
        )

    # Detect numbered headings such as:
    # 1. PAYMENT TERMS
    # 2. CONFIDENTIALITY
    # 3. TERMINATION

    pattern = re.compile(
        r"(?m)^\s*(\d+(?:\.\d+)*)[\.)]\s+([A-Z][A-Z\s,&/-]{2,})\s*$"
    )

    matches = list(pattern.finditer(full_text))

    clauses = []

    for index, match in enumerate(matches):

        start = match.end()

        if index + 1 < len(matches):
            end = matches[index + 1].start()
        else:
            end = len(full_text)

        clause_text = full_text[start:end].strip()

        heading = match.group(2).strip()

        # Find page numbers
        page_numbers = re.findall(
            r"\[PAGE:(\d+)\]",
            full_text[match.start():end]
        )

        if not clause_text:
            continue

        clauses.append({
            "clause_id": str(uuid.uuid4()),
            "heading": heading,
            "text": re.sub(
                r"\[PAGE:\d+\]",
                "",
                clause_text
            ).strip(),
            "page_start": int(page_numbers[0]) if page_numbers else None,
            "page_end": int(page_numbers[-1]) if page_numbers else None
        })

    return clauses