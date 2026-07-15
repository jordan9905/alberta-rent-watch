# Alberta Rent Watch — run it

```
cd "C:\Users\jorda\Desktop\Indivisual project"
pip install -r app\requirements.txt
python app\server.py
```

Then open **http://127.0.0.1:5000** in your browser.

- Data: reads `Dataset/download.csv` directly (6,169 rows — loads in under a second, no cache
  needed). If the CSV fails the rent-data-guard rules, the server refuses to start on purpose.
- Logs: refusals and overrides append to `app/logs/` (created automatically).
- Deploy (later): `gunicorn --chdir app server:app` — same pattern as the fire project's
  Render setup.

## Quick self-test (should all hold after any change)
- Overview, Red Deer / 2-bedroom → $1,420, +7.5%, provincial median $1,133 (n = 81).
- Community Bassano / Bachelor → "trend cannot be computed."
- Athabasca / Bachelor → 2025 has no YoY (2024 is a survey gap).
- Ask "vacancy rate in Calgary" → amber refusal, logged.
- Biggest movers, 2-bedroom 2025 → Hinton top, flagged ⚠; Greenview No. 16 absent (guard).
