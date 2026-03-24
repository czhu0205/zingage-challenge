# Zingage Technical Challenge (CS/Ops Engineer)

## Overview
This project identifies at-risk accounts using a rule-based health score and trigger engine, and generates actionable outputs using an LLM.

## Features
- Weighted health score (0–100)
- Trigger-based risk detection
- Franchise-level rollup analysis
- LLM-generated summaries and outreach
- Playbook-based action recommendations

## How to Run
```bash
pip install -r requirements.txt

# create .env
cat > .env << 'EOF'
OPENAI_API_KEY=your_openai_api_key_here
SLACK_WEBHOOK_URL=your_slack_webhook_url_here
EOF

python main.py
```