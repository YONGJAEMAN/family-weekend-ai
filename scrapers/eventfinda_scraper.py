from playwright.sync_api import sync_playwright
from pathlib import Path
import json

# Simple scraper for Eventfinda Auckland family events
URL = 'https://www.eventfinda.co.nz/whatson?location=auckland&category=family'
OUT = Path('/Users/yongjaelee/.openclaw/workspace/data/eventfinda_auckland.json')

results = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    try:
        page.goto(URL, timeout=30000)
        page.wait_for_timeout(3000)
        # More specific selectors for Eventfinda
        items = page.query_selector_all('div.teaser, div.event-listing, li.teaser')
        if not items:
            items = page.query_selector_all('article, li')
        for it in items[:200]:
            try:
                title = ''
                date = ''
                desc = ''
                link = ''
                tsel = it.query_selector('h3, .teaser__title, a')
                if tsel:
                    title = tsel.inner_text().strip()
                dsel = it.query_selector('.teaser__meta, .date, time')
                if dsel:
                    date = dsel.inner_text().strip()
                dssel = it.query_selector('.teaser__summary, p')
                if dssel:
                    desc = dssel.inner_text().strip()
                asal = it.query_selector('a')
                if asal:
                    link = asal.get_attribute('href')
                if title and date:
                    results.append({'source': URL, 'title': title, 'date': date, 'description': desc, 'link': link})
            except Exception:
                continue
    except Exception as e:
        print('ERR', e)
    browser.close()
OUT.parent.mkdir(parents=True, exist_ok=True)
# write results (overwrite)
with open(OUT,'w',encoding='utf-8') as f:
    json.dump(results,f,ensure_ascii=False,indent=2)
print('WROTE', OUT)
