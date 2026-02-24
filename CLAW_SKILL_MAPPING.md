CLAW_SKILL_MAPPING

목적: ClawHub 스킬 요청을 로컬 워크플로/스크립트로 대체하기 위한 매핑 문서입니다. 각 스킬에 대해 대체 도구, 설치 방법(명령), 운영/보안 주의사항을 정리했습니다.

1) stock-analysis (또는 stock-market-pro)
- 대체: Python 모듈 (pandas, yfinance 또는 web_fetch 기반 파서)
- 설치: python3 -m pip install --user pandas yfinance openpyxl
- 사용: 주가/시세 수집, 이동평균·볼린저 등 기술지표 계산, 엑셀 저장
- 보안/운영: API 키 필요 시 .env에 저장, PII 없음

2) browser-automation (Playwright)
- 대체: Playwright (Python) 또는 headless Chromium + playwright
- 설치: python3 -m pip install --user playwright; playwright install
- 사용: DART(공시), SEC(EDGAR), 네이버 금융 등 JS 렌더링 페이지 크롤링
- 보안/운영: 헤드리스 모드 권장, rate-limit 설정, robots 정책 준수

3) terminal-commander
- 대체: 로컬 스크립트 실행 템플릿 + 승인 워크플로 (이전 semis_and_samsung_scraper.py 방식)
- 설치: 없음(스크립트 템플릿 생성)
- 사용: Grok이 생성한 코드를 로컬에서 테스트 실행, 실행 전 [승인] 요청 필수
- 보안/운영: 네트워크 호출·파일 변경 전 승인, 로그에 민감정보 기록 금지

4) filesystem-agent
- 대체: 안전한 파일 읽기/패치 스크립트(백업 후 패치), 파이썬 유틸리티
- 설치: 없음(스크립트 제공)
- 사용: 코드 패치/파일 수정 전 항상 백업 생성 및 승인 요청
- 보안/운영: 권한과 소유권 보존, 민감파일 접근 시 마스킹('****') 적용

5) susan (pii-filter)
- 대체: 파이썬 유틸리티 함수(sanitize_pii) — 이메일/주민번호/계좌 등 마스킹
- 설치: 없음(스크립트 템플릿 제공)
- 사용: 외부 API 전송 전 모든 텍스트 SKU 검사 및 마스킹
- 보안/운영: 민감데이터 발견 시 자동 '****' 대체 및 로그에 원문 기록 금지

MANUAL APPROVAL MODE (요약)
- 적용 대상: terminal-commander, filesystem-agent, 모든 파일 변경/명령 실행
- 프롬프트 형식: [실행 요청] <간단 설명>\n영향: <네트워크/파일/시스템 변화>\n예상 결과: <파일명/출력>\n응답: [승인] 또는 [거절]
- 실행 절차: 요청 -> 사용자 응답([승인]/[거절]) -> 실행(결과 보고)

다음 단계 제안
1) 위 매핑 문서에 동의하면(또는 수정사항 지시) 저는 workspace에 코어 템플릿(파이썬 유틸리티: stock-analysis.py, playwright_scraper.py, pii_filter.py, approval_helper.md)을 생성하겠습니다.
2) 이후 NVDA(엔비디아) 테스트 조회 방식을 선택해 주세요: web_fetch(가볍고 빠름) 또는 playwright(정밀, JS 렌더링 페이지 정확 추출).
