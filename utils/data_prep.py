def extract_parent(name):
    return str(name).split("-")[0].strip()


def parse_percent(value):
    return float(str(value).replace("%", "").strip())


def parse_days_since_qbr(value):
    text = str(value).strip().lower()
    if text == "never":
        return 999
    return int(text.split()[0])


def normalize_accounts(df):
    rename_map = {
        "Customer Name": "customer_name",
        "CSM Assigned": "csm",
        "Days Since Last Login": "days_since_login",
        "Feature Adoption %": "feature_adoption",
        "Open Support Tickets": "open_tickets",
        "Last QBR Date": "days_since_qbr",
        "Days to Renewal": "days_to_renewal",
        "NPS Score": "nps",
    }
    df = df.rename(columns=rename_map)
    df["feature_adoption"] = df["feature_adoption"].apply(parse_percent)
    df["days_since_qbr"] = df["days_since_qbr"].apply(parse_days_since_qbr)
    return df
