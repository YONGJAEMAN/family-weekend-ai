Family Weekend AI — 프로젝트 폴더

목표
- 오클랜드 전역의 로컬 이벤트를 수집하고, 부모의 자연어 요청에 맞춰 맞춤형 나들이 코스(동선·타임라인·주차·식당 포함)를 추천합니다.

구조
- /src: 핵심 애플리케이션 코드(FastAPI, matching, planner)
- /scrapers: 사이트별 스크래퍼(Playwright templates)
- /parsers: query parser, normalizer, NER rules
- /data: 수집된 샘플 데이터(JSON/CSV)
- /docs: 설계문서 및 소스 목록

실행 가이드(개발자용)
1. 가상환경 활성화: ~/.openclaw/venv/bin/activate
2. dependencies 설치(이미 설치되어 있으면 생략): pip install -r requirements.txt
3. 스크래퍼 실행 예: python scrapers/auckland_libraries_scraper.py
4. 파서 테스트: python parsers/query_parser.py
5. FastAPI 서버(예정): uvicorn src.app:app --reload

파일 위치
- 이 폴더는 워크스페이스 내 /Users/yongjaelee/.openclaw/workspace/family_weekend_ai 입니다.

다음 단계
- (진행중) Query parser 고도화
- (대기중) 스크래퍼 3곳 맞춤화 및 샘플 수집
- (대기중) 매칭 레이어 및 간단 API
