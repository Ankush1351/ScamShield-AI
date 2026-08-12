import joblib
import re


# Load trained model
model = joblib.load("models/scam_model.pkl")


# Common suspicious words/phrases
SUSPICIOUS_PATTERNS = [
    "urgent",
    "act now",
    "immediately",
    "click here",
    "click this link",
    "verify your account",
    "account blocked",
    "account suspended",
    "account closed",
    "otp",
    "pin",
    "password",
    "cvv",
    "bank details",
    "card details",
    "send money",
    "pay now",
    "processing fee",
    "registration fee",
    "won",
    "winner",
    "lottery",
    "prize",
    "reward",
    "free gift",
    "claim now",
    "limited time",
    "government reward",
    "kyc",
    "deactivated",
    "legal action",
    "double your money"
]


def find_suspicious_patterns(message):
    """
    Find suspicious words and phrases.
    """

    message_lower = message.lower()

    found = []

    for pattern in SUSPICIOUS_PATTERNS:
        if pattern in message_lower:
            found.append(pattern)

    return found


def analyze_message(message):
    """
    Analyze a message using the ML model
    and rule-based suspicious pattern detection.
    """

    # ML prediction
    prediction = model.predict([message])[0]

    probabilities = model.predict_proba([message])[0]

    safe_probability = probabilities[0]
    scam_probability = probabilities[1]

    # Suspicious patterns
    suspicious_patterns = find_suspicious_patterns(message)

    # Link detection
    links = re.findall(
        r"https?://\S+|www\.\S+",
        message,
        re.IGNORECASE
    )

    # Determine final risk
    if scam_probability >= 0.80:
        risk = "HIGH"

    elif scam_probability >= 0.50:
        risk = "MEDIUM"

    else:
        risk = "LOW"

    # Increase risk if suspicious patterns exist
    if len(suspicious_patterns) >= 3:
        risk = "HIGH"

    elif len(suspicious_patterns) >= 1 and risk == "LOW":
        risk = "MEDIUM"

    return {
        "prediction": "SCAM" if prediction == 1 else "SAFE",
        "scam_probability": scam_probability * 100,
        "safe_probability": safe_probability * 100,
        "risk": risk,
        "suspicious_patterns": suspicious_patterns,
        "links": links
    }