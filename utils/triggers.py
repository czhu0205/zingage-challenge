def detect_triggers(row, parent_risk_counts):
    triggers = []

    if row["days_since_login"] >= 45:
        triggers.append("inactivity")

    if row["feature_adoption"] < 40:
        triggers.append("low_adoption")

    if row["open_tickets"] >= 4:
        triggers.append("support_burden")

    if row["days_to_renewal"] <= 30 and row["feature_adoption"] < 50:
        triggers.append("renewal_risk")

    if row["nps"] <= 4:
        triggers.append("low_nps")

    if row["days_since_qbr"] > 120:
        triggers.append("no_engagement")

    parent = row["parent_brand"]
    if parent_risk_counts.get(parent, 0) >= 2:
        triggers.append("rollup")

    return triggers