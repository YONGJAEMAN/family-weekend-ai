#!/usr/bin/env python3
"""
stock_analysis.py
간단한 주가 조회 및 기술지표 계산 템플릿 (yfinance 기반)
"""

import yfinance as yf
import pandas as pd
import datetime


def fetch_quote(ticker='NVDA'):
    tk = yf.Ticker(ticker)
    info = tk.history(period='1d', interval='1m')
    if info.empty:
        return None
    latest = info.iloc[-1]
    result = {
        'ticker': ticker,
        'datetime': latest.name.to_pydatetime().isoformat(),
        'close': float(latest['Close']),
        'volume': int(latest['Volume'])
    }
    return result


def main():
    q = fetch_quote('NVDA')
    print(q)

if __name__ == '__main__':
    main()
