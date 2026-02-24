from playwright.sync_api import sync_playwright
from pathlib import Path
import json

URL = 'https://www.aucklandcouncil.govt.nz/events'
OUT = Path('/Users/yongjaelee/.openclaw/workspace/data/auckland_council_events.json')
results = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    try:
        page.goto(URL, timeout=30000)
        page.wait_for_timeout(4000)
        items = page.query_selector_all('.card, .event-card, li')
        for it in items[:100]:
            title = ''
            date = ''
            desc = ''
            link = ''
            tsel = it.query_selector('h3, h2, .card-title, a')
            if tsel:
                title = tsel.inner_text().strip()
            dsel = it.query_selector('.date, time')
            if dsel:
                date = dsel.inner_text().strip()
            dssel = it.query_selector('.card-text, p')
            if dssel:
                desc = dssel.inner_text().strip()
            asal = it.query_selector('a')
            if asal:
                link = asal.get_attribute('href')
            if title:
                results.append({'source': URL, 'title': title, 'date': date, 'description': desc, 'link': link})
    except Exception as e:
        print('ERR', e)
    browser.close()
OUT.parent.mkdir(parents=True, exist_ok=True)
with open(OUT,'w',encoding='utf-8') as f:
    json.dump(results,f,ensure_ascii=False,indent=2)
print('WROTE', OUT)
