from playwright.sync_api import sync_playwright
from pathlib import Path
import json
import re

URL = 'https://www.aucklandcouncil.govt.nz/events'
OUT = Path('/Users/yongjaelee/.openclaw/workspace/data/auckland_council_events.json')
results = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    try:
        page.goto(URL, timeout=60000)
        page.wait_for_timeout(3000)
        # Select event tiles specifically
        items = page.query_selector_all('.article-tile, .article-tile--theme-events, .listing-page-group__item')
        if not items:
            items = page.query_selector_all('article, li')
        for it in items[:200]:
            try:
                text = it.inner_text().strip()
                # try to extract date (e.g., '14 MAR 2026' or '13 MAR 2026 - 15 MAR 2026')
                m = re.search(r'([0-9]{1,2}\s+[A-Z]{3}\s+[0-9]{4}(?:\s*-\s*[0-9]{1,2}\s+[A-Z]{3}\s+[0-9]{4})?)', text)
                date = m.group(1) if m else ''
                # split first line(s) to get title and description
                parts = [l.strip() for l in text.split('\n') if l.strip()]
                title = parts[1] if len(parts)>1 else (parts[0] if parts else '')
                desc = ' '.join(parts[2:4]) if len(parts)>2 else ''
                # try to find link inside tile
                a = it.query_selector('a')
                link = a.get_attribute('href') if a else ''
                if link and link.startswith('/'):
                    link = 'https://www.aucklandcouncil.govt.nz' + link
                # basic venue extraction placeholder
                venue = ''
                if title and date:
                    results.append({'source': URL, 'title': title, 'date': date, 'venue': venue, 'description': desc, 'link': link})
            except Exception:
                continue
    except Exception as e:
        print('ERR', e)
    browser.close()
OUT.parent.mkdir(parents=True, exist_ok=True)
# simple dedupe by title+link
existing = []
if OUT.exists():
    try:
        existing = json.loads(OUT.read_text(encoding='utf-8'))
    except Exception:
        existing = []
seen = {(r.get('title'), r.get('link')) for r in existing}
new = []
for r in results:
    key = (r.get('title'), r.get('link'))
    if key not in seen:
        new.append(r)
        seen.add(key)
merged = existing + new
with open(OUT,'w',encoding='utf-8') as f:
    json.dump(merged,f,ensure_ascii=False,indent=2)
print('WROTE', OUT, 'found', len(results))
