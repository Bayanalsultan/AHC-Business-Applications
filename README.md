# Sales Lead Cleaner

Cleans 10 **synthetic** sales leads and prepares them for a simulated Salesforce Lead import. No Salesforce account or API is needed.

| File | Description |
|---|---|
| `clean_leads.py` | Cleaning script |
| `data/leads_raw.csv` | Original leads |
| `data/leads_salesforce.csv` | Clean, import-ready leads |
| `data/leads_rejected.csv` | Rejected leads with the reason |
| `data/summary.csv` | Counts |

```bash
pip install -r requirements.txt
python clean_leads.py
```

**Result:** 10 leads, 2 rejected, 2 duplicates removed, 6 ready for import.
