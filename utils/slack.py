import os
import requests
from dotenv import load_dotenv

load_dotenv()

SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")

# For demo/testing, map fake owners to your real Slack user ID
USER_MAP = {
    "Jessica": "U0ANE0GPNSW",
}

def send_slack_alert(customer_name, csm, health_score, triggers, summary, action):
    if not SLACK_WEBHOOK_URL:
        raise RuntimeError("SLACK_WEBHOOK_URL is not set.")

    mention = f"<@{USER_MAP[csm]}>" if csm in USER_MAP else csm

    payload = {
        "text": f"At-risk account detected: {customer_name}",
        "blocks": [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": (
                        f"🚨 *At-risk account detected*\n"
                        f"*Customer:* {customer_name}\n"
                        f"*Owner:* {mention}\n"
                        f"*Health Score:* {health_score:.1f}\n"
                        f"*Triggers:* {', '.join(triggers)}\n"
                        f"*Recommended action:* {action}"
                    ),
                },
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*Summary:*\n{summary}",
                },
            },
        ],
    }

    response = requests.post(SLACK_WEBHOOK_URL, json=payload, timeout=10)
    response.raise_for_status()
    return response.text