# 🎓 University Advancement Analytics

**Donor Retention, Pledge Conversion & Alumni Engagement Analysis**  
**Author:** Chethana Manjunath  
**Tools:** Python · Power BI · Pandas · Matplotlib · Seaborn

---

## Project Overview

A complete end-to-end analytics project simulating a real university Advancement Services environment. Analyses 500 donors and 1,248 gift records across 2018–2024 to surface actionable insights on donor retention, pledge-to-cash conversion, campaign performance, and alumni engagement.

## What's Inside

| File | Description |
|------|-------------|
| `generate_data.py` | Generates all realistic sample datasets |
| `Advancement_Analytics.ipynb` | Full Python analysis notebook |
| `donors.csv` | 500 donor records with demographics and flags |
| `gifts.csv` | 1,248 pledge/gift transactions |
| `alumni_engagement.csv` | Event attendance records |
| `campaign_summary.csv` | Aggregated campaign metrics |
| `powerbi_*.csv` | Power BI-ready export tables |
| `chart_*.png` | Analysis charts (auto-generated) |

## Key Analyses

1. **Donor Retention** — Year-over-year retained vs lapsed donor tracking
2. **Pledge Conversion** — Pledged vs cash received by year and channel
3. **Campaign ROI** — Conversion rates and revenue per campaign
4. **Engagement Correlation** — Alumni event attendance vs giving behaviour
5. **Donor Segmentation** — RFM-style Champion / Loyal / At Risk / Lapsed segments
6. **Power BI Export** — Clean fact and dimension tables ready for dashboard

## Setup

```bash
pip install pandas numpy matplotlib seaborn jupyter

# Generate datasets
python generate_data.py

# Open notebook
jupyter notebook Advancement_Analytics.ipynb
```

## Power BI Dashboard

Import all `powerbi_*.csv` files into Power BI Desktop and build:
- KPI cards: Total Donors, Total Cash, Conversion Rate, Avg Gift
- Line chart: Retention Rate by Fiscal Year
- Stacked bar: Retained vs Lapsed
- Bar chart: Campaign Conversion Rates
- Donut: Donor Segments
- Matrix: Faculty × Prospect Rating heatmap
