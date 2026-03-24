import pandas as pd
from utils.scoring import compute_health_score
from utils.triggers import detect_triggers
from utils.actions import recommend_action
from utils.llm import generate_summary
from utils.data_prep import extract_parent, normalize_accounts
from utils.slack import send_slack_alert



def main():
    df = pd.read_csv("accounts.csv")
    df = normalize_accounts(df)

    # normalize
    df["parent_brand"] = df["customer_name"].apply(extract_parent)

    # compute scores
    df["health_score"] = df.apply(compute_health_score, axis=1)

    # first pass: count risky accounts per parent
    df["is_risky"] = df["health_score"] < 60
    parent_counts = df[df["is_risky"]].groupby("parent_brand").size().to_dict()

    results = []

    for _, row in df.iterrows():
        triggers = detect_triggers(row, parent_counts)

        if not triggers:
            continue  # skip healthy accounts

        action = recommend_action(triggers)
        parent_risk_count = parent_counts.get(row["parent_brand"], 0)
        summary = generate_summary(row, triggers, parent_risk_count)

        results.append({
            "customer": row["customer_name"],
            "csm": row["csm"],
            "score": round(row["health_score"], 1),
            "triggers": triggers,
            "action": action,
            "summary": summary
        })

    action_priority = {}
    for item in results:
        action = item["action"]
        if action not in action_priority or item["score"] < action_priority[action]:
            action_priority[action] = item["score"]
    results.sort(key=lambda r: (action_priority[r["action"]], r["action"], r["score"]))

    # Send Slack alerts in the same priority order as output.
    for r in results:
        if r["csm"] == "Jessica":
            try:
                send_slack_alert(
                    customer_name=r["customer"],
                    csm=r["csm"],
                    health_score=r["score"],
                    triggers=r["triggers"],
                    summary=r["summary"],
                    action=r["action"],
                )
            except Exception as exc:
                print(f"Slack alert failed for {r['customer']}: {exc}")

    # print results grouped by action, ordered by urgency
    current_action = None
    for r in results:
        if r["action"] != current_action:
            current_action = r["action"]
            print(f"\n=== Action Group: {current_action} ===")
        print("\n---")
        print(f"Customer: {r['customer']}")
        print(f"Score: {r['score']}")
        # print(f"Triggers: {r['triggers']}")
        print(f"Action: {r['action']}")
        print(f"Summary:\n{r['summary']}")


if __name__ == "__main__":
    main()