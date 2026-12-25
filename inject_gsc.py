from pathlib import Path
import re

TOKEN = "bNEd929pKWnv3eiyLRpK56n4W0SSEIggL_geAzB2jk4"
TAG = f'<meta name="google-site-verification" content="{TOKEN}" />'
ROOT = Path("dist")
updated = 0
skipped = 0

if not ROOT.exists():
    raise SystemExit("ERROR: dist/ not found. Run build.py first.")

for path in ROOT.rglob("*.html"):
    html = path.read_text(encoding="utf-8", errors="replace")
    if re.search(r'<meta\s+name=["\']google-site-verification["\']', html, re.I):
        html = re.sub(
            r'<meta\s+name=["\']google-site-verification["\'][^>]*>',
            TAG, html, count=1, flags=re.I
        )
    elif re.search(r'<head\b[^>]*>', html, re.I):
        html = re.sub(r'(<head\b[^>]*>)', r'\1\n' + TAG, html, count=1, flags=re.I)
    else:
        skipped += 1
        continue
    path.write_text(html, encoding="utf-8")
    updated += 1

print(f"GSC tag inserted/verified: {updated} pages; skipped: {skipped}")
if updated == 0:
    raise SystemExit("ERROR: No HTML pages were updated.")
