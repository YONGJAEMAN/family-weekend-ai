#!/usr/bin/env python3
"""
pii_filter.py
간단한 PII 마스킹 유틸리티
"""
import re

PII_PATTERNS = [
    # simple email
    (re.compile(r"[\w\.-]+@[\w\.-]+"), '<EMAIL>'),
    # simple Korean resident registration number pattern (very rough)
    (re.compile(r"\b\d{6}-\d{7}\b"), '****'),
    # bank account like patterns (very rough)
    (re.compile(r"\b\d{2,6}-\d{2,6}-\d{2,6}\b"), '****'),
]


def mask_pii(text):
    s = text
    for pat, repl in PII_PATTERNS:
        s = pat.sub(repl, s)
    return s

if __name__ == '__main__':
    print(mask_pii('contact: test@example.com / rrn: 901231-1234567 / acc: 123-456-7890'))
