# BudgetPilot Phase-1 MVP demo

Runs the RFC-001 morning loop end to end on a simulated store (Kibblewise, fictional smart pet feeder, ~$45k/month ad spend).

```
python generate_sample_data.py   # builds BudgetPilot_Demo.xlsx (Config / Fact_Daily_Data / Fact_Advertorial / Action_Card)
python macro_solver.py           # fits, decides, writes Action_Card + Advertorial_Plan + Audit_Log back, builds output/dashboard.html
python test_solver.py            # the RFC "MVP Verification Checklist" as tests
```

To use a real Google Sheet: import `BudgetPilot_Demo.xlsx` into Google Sheets (same tab names), share it as
"anyone with the link can view", then run `python macro_solver.py --gsheet-id <sheet id>`. Results are written to
`BudgetPilot_Output.xlsx` and the dashboard. Writing back into the Google Sheet needs a service account (gspread),
which is not wired up yet.

| File | Role |
|---|---|
| `generate_sample_data.py` | Simulates 30 days from known "true" curves; truth goes to `output/ground_truth.json` for checking recovery |
| `macro_solver.py` | Steps A-D from RFC section 6, the audit quadruple, and a checklist gate that blocks output if any rule fails |
| `dashboard_template.html` | Client-facing page (EN / 中文); the solver embeds its JSON into it |
| `test_solver.py` | Damping at -15.0% when Meta mROAS is 0; capital preserved when every channel is saturated; search-headroom cap; confidence hold; missing-field block |

Requires Python 3.10+, numpy, scipy, pandas, openpyxl.
