def recommend_action(triggers):
    if "renewal_risk" in triggers:
        return "renewal_rescue"
    if "rollup" in triggers:
        return "leadership_escalation"
    if "support_burden" in triggers:
        return "support_escalation"
    if "low_nps" in triggers:
        return "relationship_repair"
    if "inactivity" in triggers:
        return "reengagement"
    if "low_adoption" in triggers:
        return "product_training"
    return "watchlist"