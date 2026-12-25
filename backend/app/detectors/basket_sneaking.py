
import re
from typing import Any


BASKET_SNEAKING_PATTERNS = {
    "preselected_addon": [
        r"\b(add|include)\s+(an?\s+)?(extended\s+warranty|insurance|protection\s+plan)\b",
        r"\b(preselected|selected\s+by\s+default)\b",
    ],
    "unrequested_service": [
        r"\b(gift\s+wrapping|premium\s+support|shipping\s+protection)\b",
        r"\b(added\s+to\s+your\s+cart\s+automatically|automatically\s+added)\b",
    ],
    "optional_extra": [
        r"\b(additional\s+service|optional\s+addon|extra\s+coverage)\b",
        r"\b(you\s+have\s+been\s+enrolled)\b",
    ],
}


def detect_basket_sneaking(page_text: str) -> dict[str, Any]:
    """
    Identify text signals that may indicate basket sneaking.

    Text matching alone cannot confirm that an item was added without consent.
    Cart state or interaction evidence is needed for confirmation.
    """

    if not isinstance(page_text, str) or not page_text.strip():
        return {
            "pattern": "Basket Sneaking",
            "status": "Not Detected",
            "confidence": 0.0,
            "evidence": [],
            "message": "No page text available for analysis.",
        }

    text = re.sub(r"\s+", " ", page_text).strip()
    evidence = []

    for category, patterns in BASKET_SNEAKING_PATTERNS.items():
        for pattern in patterns:
            for match in re.finditer(pattern, text, re.IGNORECASE):
                evidence.append({
                    "category": category,
                    "matched_text": match.group(0),
                    "start": match.start(),
                    "end": match.end(),
                })

    if evidence:
        return {
            "pattern": "Basket Sneaking",
            "status": "Potential Signal Detected",
            "confidence": min(0.90, 0.60 + 0.10 * len(evidence)),
            "evidence": evidence,
            "message": (
                "Possible basket sneaking signals were found. "
                "Further cart-state evidence is required to verify "
                "whether an item or service was added without consent."
            ),
        }

    return {
        "pattern": "Basket Sneaking",
        "status": "Not Detected",
        "confidence": 0.0,
        "evidence": [],
        "message": "No matching basket sneaking phrases were found.",
    }
