import re


DRIP_PRICING_PATTERNS = {
    "additional_fee": [
        r"\bservice fee\b",
        r"\bhandling fee\b",
        r"\bconvenience fee\b",
        r"\bprocessing fee\b",
        r"\bextra charge\b",
        r"\badditional charge\b",
    ],
    "late_price_disclosure": [
        r"\bfees applied at checkout\b",
        r"\badditional fees at checkout\b",
        r"\bprice excludes fees\b",
        r"\bexcluding taxes and fees\b",
        r"\bcharges added at checkout\b",
    ],
    "price_increase": [
        r"\bsubtotal increased\b",
        r"\btotal price increased\b",
        r"\bprice updated at checkout\b",
        r"\bfinal price may vary\b",
    ],
}


def detect_drip_pricing(page_text: str) -> dict:
    text = page_text.lower()

    detected_evidence = []

    for category, patterns in DRIP_PRICING_PATTERNS.items():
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
            "Possible hidden or late-disclosed charges were identified. "
            "Checkout price comparison is needed to verify the signal."
        )
    else:
        signal_score = 0.0
        status = "Not Detected"
        message = (
            "No known drip pricing text signals were found. "
            "This does not guarantee that hidden charges are absent."
        )

    return {
        "pattern": "Drip Pricing",
        "status": status,
        "signal_score": round(signal_score, 2),
        "evidence": detected_evidence,
        "message": message,
    }