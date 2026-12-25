import re
from typing import Any


# Common urgency phrases found on e-commerce websites
URGENCY_PATTERNS = {
    "limited_stock": [
        r"\bonly\s+\d+\s+(items?|products?|units?|pieces?)\s+left\b",
        r"\blimited\s+stock\b",
        r"\blow\s+stock\b",
        r"\b(almost|nearly)\s+sold\s+out\b",
        r"\bstock\s+running\s+out\b",
    ],
    "countdown_pressure": [
        r"\boffer\s+ends?\s+in\s+\d+\s+(minutes?|seconds?|hours?)\b",
        r"\bdeal\s+expires?\s+in\s+\d+\s+(minutes?|seconds?|hours?)\b",
        r"\bhurry\s*!?\s*ends?\s+soon\b",
        r"\btime\s+is\s+running\s+out\b",
    ],
    "urgency_language": [
        r"\bhurry\s+up\b",
        r"\bbuy\s+now\s+before\s+it's\s+too\s+late\b",
        r"\blast\s+chance\b",
        r"\bdon't\s+miss\s+out\b",
        r"\bact\s+now\b",
        r"\blimited\s+time\s+offer\b",
    ],
}


def detect_false_urgency(page_text: str) -> dict[str, Any]:
    """
    Detect urgency-related language in collected website text.

    This detector identifies suspicious urgency signals.
    It does not prove that the urgency claim is deceptive.
    """

    if not isinstance(page_text, str) or not page_text.strip():
        return {
            "pattern": "False Urgency",
            "status": "Not Detected",
            "confidence": 0.0,
            "evidence": [],
            "message": "No page text available for analysis.",
        }

    text = re.sub(r"\s+", " ", page_text).strip()
    evidence = []

    for category, patterns in URGENCY_PATTERNS.items():
        for pattern in patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)

            for match in matches:
                evidence.append({
                    "category": category,
                    "matched_text": match.group(0),
                    "start": match.start(),
                    "end": match.end(),
                })

    # Remove duplicate evidence entries
    unique_evidence = []
    seen = set()

    for item in evidence:
        key = (
            item["category"],
            item["matched_text"].lower(),
            item["start"],
        )

        if key not in seen:
            seen.add(key)
            unique_evidence.append(item)

    if unique_evidence:
        return {
            "pattern": "False Urgency",
            "status": "Potential Signal Detected",
            "confidence": min(0.95, 0.60 + 0.10 * len(unique_evidence)),
            "evidence": unique_evidence,
            "message": (
                "Urgency-related language was identified. "
                "Additional evidence is required to determine whether "
                "the urgency claim is deceptive."
            ),
        }

    return {
        "pattern": "False Urgency",
        "status": "Not Detected",
        "confidence": 0.0,
        "evidence": [],
        "message": "No matching urgency-related phrases were found.",
    }
