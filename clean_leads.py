import pandas as pd

INPUT = "data/leads_raw.csv"
CLEAN = "data/leads_salesforce.csv"
REJECTED = "data/leads_rejected.csv"
SUMMARY = "data/summary.csv"

STATUS_MAP = {
    "New": "Open - Not Contacted",
    "Contacted": "Working - Contacted",
    "Qualified": "Working - Contacted",
    "Lost": "Closed - Not Converted",
}

df = pd.read_csv(INPUT, dtype=str, keep_default_na=False)
total = len(df)

for column in df.columns:
    df[column] = df[column].str.strip()
df["email"] = df["email"].str.lower()

missing_name = df["name"] == ""
missing_email = df["email"] == ""
is_rejected = missing_name | missing_email

rejected = df[is_rejected].copy()
rejected["reason"] = "missing email"
rejected.loc[rejected["name"] == "", "reason"] = "missing name"
rejected.loc[(rejected["name"] == "") & (rejected["email"] == ""), "reason"] = "missing name and email"

valid = df[~is_rejected]
unique = valid.drop_duplicates(subset="email", keep="first")
duplicates = len(valid) - len(unique)

parts = unique["name"].str.rsplit(n=1)
salesforce = pd.DataFrame({
    "FirstName": parts.apply(lambda p: " ".join(p[:-1])),
    "LastName": parts.str[-1],
    "Company": unique["company"],
    "Email": unique["email"],
    "Status": unique["status"].map(STATUS_MAP).fillna("Open - Not Contacted"),
})

summary = pd.DataFrame({
    "metric": ["total_leads", "rejected_leads", "duplicate_emails_removed", "leads_ready_for_import"],
    "count": [total, len(rejected), duplicates, len(salesforce)],
})

salesforce.to_csv(CLEAN, index=False)
rejected.to_csv(REJECTED, index=False)
summary.to_csv(SUMMARY, index=False)
print(summary.to_string(index=False))
