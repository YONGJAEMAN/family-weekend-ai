오클랜드(전체) 이벤트 수집 대상 목록 — 우선순위 및 접근 방법
생성일: 2026-02-24
범위: 오클랜드 전역 (North Shore / Central / South / West 포함)

우선 수집 소스(권장 20+)
1. Auckland Libraries (Region-wide events pages) — 각 지점 이벤트 페이지 수집 (HTML)
2. Auckland Council Events Portal (Auckland Council / local boards) — 공식 공지/이벤트 캘린더 (API/HTML)
3. Eventfinda (뉴질랜드 지역 이벤트 검색 엔진) — 필터: Auckland
4. Eventbrite (Auckland 필터) — 공개 이벤트
5. Meetup (Auckland 지역 그룹 이벤트) — 공개 그룹 이벤트
6. Local Board websites (예: Waitematā, Ōrākei, Albert-Eden 등) — 커뮤니티 행사
7. Westfield 쇼핑몰(Albany, St Lukes 등) 이벤트 페이지
8. Sylvia Park 쇼핑센터 이벤트 페이지
9. YMCA Auckland / community centres — 프로그램/워크숍
10. Auckland Art Gallery / local museums (Auckland War Memorial Museum) — 가족용 이벤트
11. Auckland Council Libraries Programs (스토리타임, 어린이 워크숍) — 지점별
12. Auckland Transport / public transport events (지역 캠페인, 오프라인 이벤트)
13. Local primary schools (공개 행사 게시판) — 공개 페이지 우선
14. 지역 커뮤니티 센터(community hubs) 웹사이트 — workshop/holiday programs
15. Local newspapers / community news (Stuff Auckland, local community papers) — 이벤트 캘린더
16. Facebook Public Events (지역 공개 행사) — 공개 이벤트 크롤링(허용범위 확인)
17. Local museums / libraries Meetup 포스트
18. Parks and Recreation (Regional parks 이벤트) — 자연·가족 행사
19. Shopping centre event listings (smaller malls, local plazas)
20. Kid-friendly activity providers (예: Little Sparks, Playcentre) — 공개 행사
21. Local churches / community groups (공개 행사) — 크롤링 검토
22. Council-run holiday programmes (school holiday programmes) — 연중 이벤트
23. Local markets (e.g., La Cigale, Matakana Markets) — 마켓 이벤트
24. Local radio / community bulletin boards (온라인) — 이벤트 알림
25. Tourism / i-SITE events (Auckland i-SITE / Visit Auckland) — 가족 대상 행사

접근 방식(간단)
- 우선순위: (1) Auckland Libraries, (2) Auckland Council, (3) Eventfinda/Eventbrite, (4) 주요 쇼핑몰 및 YMCA, (5) Local Boards → 초기 PoC는 상위 8~10개 소스로 시작
- 수집 방법: Playwright (동적 페이지), requests + BeautifulSoup (정적), RSS(가능 시), 공개 API(Eventbrite), CSV/ICS 파싱
- 데이터 정규화 스키마: {id, title, description, start_datetime, end_datetime, venue{name,addr,suburb,postcode,lat,lng}, indoor:boolean, free:boolean, age_range, tags, source, source_url, last_seen}
- 지역(Geolocation): 주소→geocode(Lat/Lng) 변환 필요(사용자 출발지 기반 거리 계산). OpenRouteService / Nominatim(오픈) 우선 권장
- 갱신 주기: 실시간/매일/주간(소스별 차등). 빈번히 변경되는 소스는 1~6시간 주기 권장
- 모니터링: 소스별 스키마 변경 감지(간단한 checksum/HTML signature) 및 실패 알림

법적·윤리적 고려
- Facebook/그룹 등 크롤링 시 공개범위 확인 및 robots.txt 준수
- 학교·교회 등 민감정보는 공개 게시 항목만 수집, 개인정보(학생명 등)는 수집 금지

다음 단계 제안
- 제가 바로 첫 Playwright 스크래퍼 템플릿(예: Auckland Libraries)과 샘플 데이터(최대 30건) 수집 스크립트를 생성해 드릴까요? (요청: [승인] 필요)
- 또는 우선 소스 우선순위 수정·특정 지역(예: Central Auckland) 집중 원하면 알려주세요.

파일 위치: /Users/yongjaelee/.openclaw/workspace/auckland_event_sources.md
