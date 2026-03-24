import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = None


def _get_client():
    global client
    if client is None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError(
                "OPENAI_API_KEY is not set. Add it to your environment or .env file."
            )
        client = OpenAI(api_key=api_key)
    return client

def generate_summary(row, triggers, parent_risk_count=0):
    franchise_note = ""
    if "rollup" in triggers or parent_risk_count >= 2:
        franchise_note = (
            f"\nFranchise Trend: This parent brand has {parent_risk_count} "
            "at-risk account(s), suggesting a broader pattern."
        )

    prompt = f"""
Customer: {row['customer_name']}
CSM: {row['csm']}
Health Score: {row['health_score']:.1f}

Signals:
- Days since login: {row['days_since_login']}
- Adoption: {row['feature_adoption']}%
- Tickets: {row['open_tickets']}
- Days to renewal: {row['days_to_renewal']}
- NPS: {row['nps']}

Triggers: {triggers}
{franchise_note}

Explain why this account is at risk and suggest next step.
Keep it concise and usable by a CS rep.
"""

    try:
        response = _get_client().chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
    except Exception:
        # Keep pipeline usable when API access is unavailable.
        trigger_text = ", ".join(triggers) if triggers else "no major risk signals"
        fallback_summary = (
            f"{row['customer_name']} shows risk signals: {trigger_text}. "
            f"Prioritize outreach by {row['csm']} this week and align on a "
            "recovery plan focused on product adoption and renewal readiness."
        )
        if "rollup" in triggers or parent_risk_count >= 2:
            fallback_summary += (
                f" Franchise trend note: {parent_risk_count} account(s) in this "
                "parent brand are currently at risk."
            )
        return fallback_summary