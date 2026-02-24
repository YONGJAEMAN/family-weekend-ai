#!/usr/bin/env python3
"""
semis_and_samsung_scraper.py
간단한 뉴스(반도체) + 삼성전자 투자자별 매매동향 스크래퍼
출력: Excel 파일 (semis_and_samsung_<timestamp>.xlsx)

주의: 일부 사이트는 JS 렌더링을 사용하여 requests로는 데이터가 완전하지 않을 수 있습니다.
필요하면 Playwright/selenium 기반 버전으로 확장하세요.
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import datetime
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')


def fetch_naver_finance_news(rank_url='https://finance.naver.com/news/news_list.naver?mode=RANK'):
    """네이버 금융 뉴스 랭크 페이지에서 '반도체' 관련 기사 제목과 링크를 수집합니다.(간단 구현)
    페이지 구조 변경 시 선택자 수정 필요.
    """
    logging.info('Fetching news from %s', rank_url)
    r = requests.get(rank_url, timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, 'html.parser')

    items = []
    # 페이지 내 모든 링크에서 '반도체' 텍스트 포함 항목 추출 (간단 룰)
    for a in soup.find_all('a'):
        text = a.get_text(strip=True)
        href = a.get('href') or ''
        if not text:
            continue
        if '반도체' in text or 'semiconductor' in text.lower():
            link = href if href.startswith('http') else 'https://finance.naver.com' + href
            items.append({'title': text, 'link': link})

    df = pd.DataFrame(items)
    logging.info('Found %d semiconductor-related news items', len(df))
    return df


def fetch_samsung_investor_table(code='005930'):
    """삼성전자(005930) 종목 페이지에서 투자자별 매매동향 요약(간단 텍스트 리프 또는 일부 테이블)을 가져옵니다.
    - 네이버 페이지 구조에 따라 추가 파싱 개선 필요
    """
    url = f'https://finance.naver.com/item/main.naver?code={code}'
    logging.info('Fetching Samsung Electronics page: %s', url)
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, 'html.parser')

    # 시도: 투자자별 매매동향 텍스트 영역의 일부를 추출해서 DataFrame으로 저장
    # (정확한 테이블 추출은 페이지의 HTML 구조에 의존하므로 필요 시 선택자 조정)
    investors = []

    # try to find recent investor table rows by searching for known heading
    try:
        # find investor table by id or class if present
        # fallback: capture a chunk of text for manual inspection
        tbl = soup.find('div', {'class': 'section inner_sub'} )
        if tbl:
            text = tbl.get_text(separator='|', strip=True)
            investors.append({'raw': text[:5000]})
        else:
            investors.append({'raw': soup.get_text(separator='|')[:5000]})
    except Exception as e:
        logging.warning('Failed to parse investor table cleanly: %s', e)
        investors.append({'raw': 'parse_failed'})

    df = pd.DataFrame(investors)
    return df


def save_to_excel(df_news, df_inv, prefix='semis_and_samsung'):
    now = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'{prefix}_{now}.xlsx'
    logging.info('Saving results to %s', filename)
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        df_news.to_excel(writer, sheet_name='semiconductor_news', index=False)
        df_inv.to_excel(writer, sheet_name='samsung_investors', index=False)
    return filename


def main():
    df_news = fetch_naver_finance_news()
    df_inv = fetch_samsung_investor_table('005930')
    out = save_to_excel(df_news, df_inv)
    print('Saved:', out)


if __name__ == '__main__':
    main()
