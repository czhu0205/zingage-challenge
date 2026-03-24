def score_login(days):
    if days <= 7: return 100
    elif days <= 21: return 75
    elif days <= 45: return 40
    else: return 10

def score_adoption(pct):
    if pct >= 75: return 100
    elif pct >= 50: return 70
    elif pct >= 30: return 40
    else: return 10

def score_tickets(n):
    if n == 0: return 100
    elif n <= 2: return 75
    elif n <= 4: return 40
    else: return 10

def score_qbr(days):
    if days <= 45: return 100
    elif days <= 90: return 70
    elif days <= 120: return 40
    else: return 10

def score_renewal(days):
    if days > 90: return 100
    elif days > 30: return 75
    elif days > 15: return 50
    else: return 20

def score_nps(nps):
    if nps >= 9: return 100
    elif nps >= 7: return 75
    elif nps >= 5: return 40
    else: return 10


def compute_health_score(row):
    return (
        score_adoption(row["feature_adoption"]) * 0.25 +
        score_login(row["days_since_login"]) * 0.20 +
        score_tickets(row["open_tickets"]) * 0.15 +
        score_qbr(row["days_since_qbr"]) * 0.15 +
        score_renewal(row["days_to_renewal"]) * 0.15 +
        score_nps(row["nps"]) * 0.10
    )