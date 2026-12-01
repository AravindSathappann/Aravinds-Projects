"""Check feature extraction and hybrid rules independently of the trained model."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.feature_engineering import extract_manual_features, count_keyword_hits
from src.risk_model import apply_hybrid_risk_rules

CASES = [
    ("Customer: I have been waiting for two weeks for a response. This is unacceptable. If your manager cannot resolve this complaint today, I will close my account and take my business elsewhere.", "Escalation Risk", "Fraud Risk"),
    ("Customer: Your financial advisor failed to disclose the investment risks and guaranteed returns without providing the required regulatory disclosures.", "Compliance Risk", "Fraud Risk"),
    ("Customer: I noticed several unauthorized transactions on my credit card. I believe someone stole my identity and accessed my bank account without permission.", "Fraud Risk", "Normal Support"),
    ("Customer: Hello, I would like to update my mailing address. Thank you for your help.", "Normal Support", "Fraud Risk"),
    ("Customer: I urgently need to update my mailing address today, right now.", "Normal Support", "Normal Support"),
]

if __name__ == "__main__":
    assert count_keyword_hits("coffee", ["fee"]) == 0
    assert count_keyword_hits("my card was stolen", ["card was stolen", "stolen"]) == 1
    for text, expected, mock_ml in CASES:
        features = extract_manual_features(text)
        final, reason = apply_hybrid_risk_rules(mock_ml, features)
        assert final == expected, (expected, final, features)
        print(f"PASS: {expected}")
    print("All targeted feature/rule checks passed. These are not ML accuracy tests.")
