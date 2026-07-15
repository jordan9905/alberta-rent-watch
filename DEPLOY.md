# Deploy — Alberta Rent Watch

Same pipeline as the fire project: GitHub → Render.

1. Repair git once (PowerShell in the project folder):
   `rmdir /s /q .git` then `git init` , `git add -A` , `git commit -m "Alberta Rent Watch"`
2. Create a GitHub repo and push (`git remote add origin … && git push -u origin main`).
3. On render.com: New → Blueprint → point at the repo. `render.yaml` does the rest
   (gunicorn serves `app/server.py`; the 0.5 MB `Dataset/download.csv` is committed, so no
   cache step is needed — the guard runs at import and refuses to serve bad data).
4. Verify the live URL against the oracle: Red Deer 2-bed 2025 = $1,420, +7.5%,
   provincial median $1,133 (n = 81); ask "vacancy rate" → amber refusal.
