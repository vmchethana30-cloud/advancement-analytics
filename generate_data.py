import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

# ── Constants ──────────────────────────────────────────────────────────────────
N_DONORS = 500
START_DATE = datetime(2018, 1, 1)
END_DATE   = datetime(2024, 12, 31)

FACULTIES    = ["Engineering", "Medicine", "Business", "Arts", "Science", "Law", "Education"]
CAMPAIGNS    = ["Annual Fund 2019", "Annual Fund 2020", "Annual Fund 2021",
                "Annual Fund 2022", "Annual Fund 2023", "Annual Fund 2024",
                "Scholarship Drive", "Research Fund", "Capital Campaign", "Alumni Reunion"]
CHANNELS     = ["Direct Mail", "Email", "Phone", "Online", "Event", "Major Gift Officer"]
STATES       = ["QLD", "NSW", "VIC", "WA", "SA", "TAS", "ACT", "NT"]
PROSPECT_RATINGS = ["A", "B", "C", "D"]

def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

# ── 1. Donors master table ─────────────────────────────────────────────────────
donor_ids = [f"D{str(i).zfill(5)}" for i in range(1, N_DONORS + 1)]

grad_years = np.random.randint(1975, 2020, N_DONORS)
ages       = 2024 - grad_years + 22

donors = pd.DataFrame({
    "donor_id":        donor_ids,
    "first_name":      [f"Donor{i}" for i in range(1, N_DONORS + 1)],
    "last_name":       [f"Alumni{i}" for i in range(1, N_DONORS + 1)],
    "faculty":         np.random.choice(FACULTIES, N_DONORS),
    "grad_year":       grad_years,
    "age":             ages,
    "state":           np.random.choice(STATES, N_DONORS, p=[0.35,0.25,0.20,0.08,0.05,0.02,0.03,0.02]),
    "prospect_rating": np.random.choice(PROSPECT_RATINGS, N_DONORS, p=[0.10,0.25,0.40,0.25]),
    "is_major_donor":  np.random.choice([True, False], N_DONORS, p=[0.08, 0.92]),
    "alumni_engaged":  np.random.choice([True, False], N_DONORS, p=[0.55, 0.45]),
    "deceased":        np.random.choice([True, False], N_DONORS, p=[0.02, 0.98]),
    "email_valid":     np.random.choice([True, False], N_DONORS, p=[0.85, 0.15]),
    "address_valid":   np.random.choice([True, False], N_DONORS, p=[0.90, 0.10]),
})

donors.to_csv("donors.csv", index=False)
print(f"donors.csv → {len(donors)} rows")

# ── 2. Pledges & gifts table ───────────────────────────────────────────────────
records = []
for donor_id in donor_ids:
    # each donor makes between 0 and 8 pledge interactions
    n = np.random.choice([0,1,2,3,4,5,6,7,8], p=[0.15,0.18,0.20,0.17,0.12,0.08,0.05,0.03,0.02])
    for _ in range(n):
        pledge_date   = random_date(START_DATE, END_DATE)
        campaign      = random.choice(CAMPAIGNS)
        channel       = random.choice(CHANNELS)
        pledge_amount = round(np.random.choice(
            [50,100,150,200,250,500,750,1000,2500,5000,10000],
            p=[0.15,0.20,0.18,0.12,0.10,0.10,0.06,0.04,0.02,0.02,0.01]
        ), 2)

        # conversion logic — major donors convert more
        donor_row = donors[donors.donor_id == donor_id].iloc[0]
        base_conv = 0.85 if donor_row.is_major_donor else 0.65
        converted = np.random.random() < base_conv

        cash_received   = pledge_amount if converted else 0.0
        days_to_payment = random.randint(1, 90) if converted else None
        payment_date    = (pledge_date + timedelta(days=days_to_payment)).strftime("%Y-%m-%d") if converted else None

        records.append({
            "pledge_id":       f"PL{random.randint(100000,999999)}",
            "donor_id":        donor_id,
            "campaign":        campaign,
            "channel":         channel,
            "pledge_date":     pledge_date.strftime("%Y-%m-%d"),
            "pledge_year":     pledge_date.year,
            "pledge_amount":   pledge_amount,
            "converted":       converted,
            "cash_received":   cash_received,
            "payment_date":    payment_date,
            "days_to_payment": days_to_payment,
            "fiscal_year":     pledge_date.year if pledge_date.month >= 7 else pledge_date.year - 1,
        })

gifts = pd.DataFrame(records)
gifts.to_csv("gifts.csv", index=False)
print(f"gifts.csv → {len(gifts)} rows")

# ── 3. Alumni engagement table ────────────────────────────────────────────────
eng_records = []
EVENT_TYPES = ["Reunion", "Webinar", "Networking", "Gala Dinner", "Campus Visit", "Online Forum"]
for donor_id in donor_ids:
    n = np.random.randint(0, 6)
    for _ in range(n):
        eng_records.append({
            "engagement_id":   f"ENG{random.randint(10000,99999)}",
            "donor_id":        donor_id,
            "event_type":      random.choice(EVENT_TYPES),
            "event_date":      random_date(START_DATE, END_DATE).strftime("%Y-%m-%d"),
            "attended":        np.random.choice([True, False], p=[0.75, 0.25]),
            "volunteered":     np.random.choice([True, False], p=[0.20, 0.80]),
        })

engagement = pd.DataFrame(eng_records)
engagement.to_csv("alumni_engagement.csv", index=False)
print(f"alumni_engagement.csv → {len(engagement)} rows")

# ── 4. Campaign summary table ─────────────────────────────────────────────────
camp_summary = gifts.groupby("campaign").agg(
    total_pledges    = ("pledge_id",     "count"),
    total_pledge_amt = ("pledge_amount", "sum"),
    total_converted  = ("converted",     "sum"),
    total_cash       = ("cash_received", "sum"),
).reset_index()
camp_summary["conversion_rate_pct"] = (camp_summary.total_converted / camp_summary.total_pledges * 100).round(1)
camp_summary["avg_gift"]            = (camp_summary.total_cash / camp_summary.total_converted.replace(0,1)).round(2)
camp_summary.to_csv("campaign_summary.csv", index=False)
print(f"campaign_summary.csv → {len(camp_summary)} rows")

print("\nAll datasets generated successfully.")
