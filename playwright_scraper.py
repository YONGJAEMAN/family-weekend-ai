#!/usr/bin/env python3
"""
playwright_scraper.py
Playwright 기반 간단 스크래퍼 템플릿 (예: 네이버 금융, EDGAR 등 동적 페이지 대응)
"""
from playwright.sync_api import sync_playwright
import json


def fetch_stock_news_naver():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto('https://finance.naver.com/news/news_list.naver?mode=RANK')
        # 예시: 첫 뉴스 타이틀 가져오기
        items = page.query_selector_all('a')
        results = []
        for a in items:
            txt = a.inner_text().strip()
            if '반도체' in txt:
                href = a.get_attribute('href')
                results.append({'title': txt, 'link': href})
        browser.close()
    return results

if __name__ == '__main__':
    print(fetch_stock_news_naver())
