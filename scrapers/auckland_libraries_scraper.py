from playwright.sync_api import sync_playwright
from pathlib import Path
import json

# Simple Playwright scraper template for Auckland Libraries events pages.
# Usage: edit the `TARGET_URLS` list with branch event pages, then run.

TARGET_URLS = [
    'https://www.aucklandlibraries.govt.nz/Pages/Events.aspx',
]

OUT = Path('/Users/yongjaelee/.openclaw/workspace/scrapers/auckland_libraries_events.json')

results = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    for url in TARGET_URLS:
        try:
            page.goto(url, timeout=30000)
            page.wait_for_timeout(2000)
            # Generic selectors: try common event list structures
            # This is a template: you may need to tweak selectors per site.
            items = page.query_selector_all('article, .event, .ev-list-item, li.event')
            if not items:
                items = page.query_selector_all('div')
            for it in items[:50]:
                try:
                    title = ''
                    date = ''
                    desc = ''
                    link = ''
                    # title
                    tsel = it.query_selector('h3, h2, .title, .event-title')
                    if tsel:
                        title = tsel.inner_text().strip()
                    # date/time
                    dsel = it.query_selector('.date, time, .event-date')
                    if dsel:
                        date = dsel.inner_text().strip()
                    # description
                    dssel = it.query_selector('p, .desc, .summary')
                    if dssel:
                        desc = dssel.inner_text().strip()
                    # link
                    asal = it.query_selector('a')
                    if asal:
                        link = asal.get_attribute('href')
                    if title or desc:
                        results.append({
                            'source': url,
                            'title': title,
                            'date': date,
                            'description': desc,
                            'link': link
                        })
                except Exception:
                    continue
        except Exception as e:
            print('Failed', url, e)
    browser.close()

OUT.parent.mkdir(parents=True, exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print('WROTE', OUT)
