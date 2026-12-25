import re


CONFIRM_SHAMING_PATTERNS = {
    "guilt_inducing": [
        r"\bno thanks, i don't want to save\b",
        r"\bi don't care about saving\b",
        r"\bno, i prefer to pay more\b",
        r"\bno thanks, i like paying full price\b",
        r"\bi don't want to protect my purchase\b",
    ],
    "negative_rejection": [
        r"\bno, i don't want to\b",
        r"\bno thanks, i'll miss out\b",
        r"\bdecline and lose\b",
        r"\bskip and miss\b",
        r"\bcontinue without saving\b",
    ],
    "shaming_language": [
        r"\bthat's a bad choice\b",
        r"\byou are missing out\b",
        r"\bdon't be foolish\b",
        r"\bnot smart to decline\b",
        r"\bwhy would you say no\b",
    ],
}


def detect_confirm_shaming(page_text: str) -> dict:
    text = page_text.lower()

    detected_evidence = []

    for category, patterns in CONFIRM_SHAMING_PATTERNS.items():
        for pattern in patterns:
            matches = re.finditer(pattern, text)

            for match in matches:
                detected_evidence.append({
                    "category": category,
                    "text": match.group(),
                    "start": match.start(),
                    "end": match.end(),
                })

    if detected_evidence:
        signal_score = min(
            0.9,
            0.6 + (0.1 * (len(detected_evidence) - 1))
        )

        status = "Potential Signal Detected"
        message = (
            "Potential guilt-inducing or manipulative rejection wording "
            "was identified. Contextual review is required."
        )
    else:
        signal_score = 0.0
        status = "Not Detected"
        message = (
            "No known confirm shaming text signals were found. "
            "This does not guarantee the absence of manipulative wording."
        )

    return {
        "pattern": "Confirm Shaming",
        "status": status,
        "signal_score": round(signal_score, 2),
        "evidence": detected_evidence,
        "message": message,
    }