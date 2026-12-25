from app.detectors.false_urgency import detect_false_urgency
from app.detectors.basket_sneaking import detect_basket_sneaking
from app.detectors.drip_pricing import detect_drip_pricing
from app.detectors.confirm_shaming import detect_confirm_shaming


def test_false_urgency_detected():
    text = "Hurry up! Only 2 items left in stock."
    result = detect_false_urgency(text)

    assert result["status"] == "Potential Signal Detected"
    assert len(result["evidence"]) > 0


def test_false_urgency_not_detected():
    text = "This product is available in different colors."
    result = detect_false_urgency(text)

    assert result["status"] == "Not Detected"


def test_basket_sneaking_detected():
    text = "Extended warranty preselected and automatically added to your cart."
    result = detect_basket_sneaking(text)

    assert result["status"] == "Potential Signal Detected"
    assert len(result["evidence"]) > 0


def test_basket_sneaking_not_detected():
    text = "This product comes with a standard warranty."
    result = detect_basket_sneaking(text)

    assert result["status"] == "Not Detected"


def test_drip_pricing_detected():
    text = "An additional service fee and handling fee will be charged."
    result = detect_drip_pricing(text)

    assert result["status"] == "Potential Signal Detected"
    assert len(result["evidence"]) > 0


def test_drip_pricing_not_detected():
    text = "The product price is displayed clearly."
    result = detect_drip_pricing(text)

    assert result["status"] == "Not Detected"


def test_confirm_shaming_detected():
    text = "You are missing out. This is a bad choice."
    result = detect_confirm_shaming(text)

    assert result["status"] == "Potential Signal Detected"
    assert len(result["evidence"]) > 0


def test_confirm_shaming_not_detected():
    text = "You can accept or decline the offer."
    result = detect_confirm_shaming(text)

    assert result["status"] == "Not Detected"