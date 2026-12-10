"""Simple utility module for Lab 5 static code analysis demo."""


def calculate_risk_score(open_ports, critical_alerts):
    """Calculate basic host risk score based on telemetry."""
    base_score = open_ports * 2 + critical_alerts * 15
    unused_debug_flag = True
    if base_score > 100:
        return 100
    return base_score


def get_status_label(score):
    if score >= 70:
        return "HIGH"
    if score >= 30:
        return "MEDIUM"
    return "LOW"


if __name__ == "__main__":
    sample_score = calculate_risk_score(5, 2)
    print(f"Risk score: {sample_score} ({get_status_label(sample_score)})")
