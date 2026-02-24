import re
from datetime import datetime, timedelta

# Simple rule-based query parser for Family Weekend AI
# Input: Korean natural language query (examples below)
# Output: dict with normalized filters: {
#   'date': 'YYYY-MM-DD' or {'from':..., 'to':...} or None,
#   'suburb': str or None,
#   'indoor': True/False/None,
#   'free': True/False/None,
#   'age_min': int or None,
#   'age_max': int or None,
#   'gender': 'male'/'female'/None,
#   'keywords': [str,...]
# }

WEEKDAY_MAP = {
    '월': 0, '화': 1, '수': 2, '목': 3, '금': 4, '토': 5, '일': 6
}

def parse_age(text):
    # match patterns like '7살', '7세', '만 7세', '7~9세'
    m = re.search(r'(\d{1,2})\s*(?:살|세)', text)
    if m:
        return int(m.group(1))
    m2 = re.search(r'(\d{1,2})\s*~\s*(\d{1,2})\s*(?:살|세)', text)
    if m2:
        return (int(m2.group(1)), int(m2.group(2)))
    return None


def parse_date(text, ref_date=None):
    # ref_date: datetime.date, defaults to today
    if ref_date is None:
        ref_date = datetime.now().date()
    # explicit YYYY-MM-DD
    m = re.search(r'(\d{4})[./-](\d{1,2})[./-](\d{1,2})', text)
    if m:
        y,mn,d = map(int, m.groups())
        return datetime(y,mn,d).date().isoformat()
    # relative days: 오늘, 내일, 모레
    if '오늘' in text:
        return ref_date.isoformat()
    if '내일' in text:
        return (ref_date + timedelta(days=1)).isoformat()
    if '모레' in text:
        return (ref_date + timedelta(days=2)).isoformat()
    # weekday like '이번 토요일', '다음 주 금요일'
    m = re.search(r'(이번|다음 주|다음|이번 주)?\s*([월화수목금토일])요일', text)
    if m:
        prefix, wd = m.groups()
        target_wd = WEEKDAY_MAP[wd]
        days_ahead = (target_wd - ref_date.weekday()) % 7
        if prefix and '다음' in prefix and days_ahead == 0:
            days_ahead = 7
        return (ref_date + timedelta(days=days_ahead)).isoformat()
    # phrases like '이번 주말', interpret as next Saturday
    if '주말' in text:
        # pick upcoming Saturday
        days_ahead = (5 - ref_date.weekday()) % 7
        return (ref_date + timedelta(days=days_ahead)).isoformat()
    return None


def parse_location(text):
    # naive suburb extraction: look for common Auckland area names (extendable)
    suburbs = ['North Shore', 'Albany', 'Auckland', 'Central', 'South', 'West', 'Flat Bush', 'Manukau', 'Mt Eden', 'Ponsonby']
    for s in suburbs:
        if s.lower() in text.lower() or s in text:
            return s
    # try to match '오클랜드' in Korean
    if '오클랜드' in text or 'auckland' in text.lower():
        return 'Auckland'
    return None


def parse_query(text):
    res = {
        'date': None,
        'suburb': None,
        'indoor': None,
        'free': None,
        'age_min': None,
        'age_max': None,
        'gender': None,
        'keywords': []
    }
    t = text
    # indoor/outdoor
    if '실내' in t or '실내에서' in t or '비 오는' in t or 'rainy' in t or 'rain' in t:
        res['indoor'] = True
    if '실외' in t or '야외' in t or 'outdoor' in t or 'outdoors' in t:
        res['indoor'] = False
    # free/paid
    if '무료' in t or 'free' in t:
        res['free'] = True
    if '유료' in t or 'paid' in t:
        res['free'] = False
    # age
    age = parse_age(t)
    if isinstance(age, tuple):
        res['age_min'], res['age_max'] = age
    elif isinstance(age, int):
        res['age_min'] = age
        res['age_max'] = age
    # gender
    if '여아' in t or '여자' in t or '딸' in t:
        res['gender'] = 'female'
    if '남아' in t or '남자' in t or '아들' in t:
        res['gender'] = 'male'
    # date
    dt = parse_date(t)
    res['date'] = dt
    # location
    loc = parse_location(t)
    res['suburb'] = loc
    # keywords: extract remaining nouns-ish (naive)
    # remove matched phrases
    cleaned = re.sub(r'\d{1,4}[년월일./-]|\d{1,2}시|\d{1,2}분|\d{1,2}살|\b(오늘|내일|모레|주말|이번|다음)\b', '', t)
    # extract alphanumeric and Korean syllables as keywords
    words = re.findall(r'[A-Za-z0-9\uAC00-\uD7A3]+', cleaned)
    keywords = [w for w in words if len(w) > 1]
    # simple stopwords (Korean + English) to filter from keywords
    stopwords = set(['에서','근처','있나','찾아줘','추천해줘','좋아할','만한','있는','위한','near','in','at','for','the','rainy','rain','indoors','indoor','outdoor','outdoors','free','paid','kids','child','children','yo','yr','year'])
    # filter keywords
    keywords = [w for w in keywords if w.lower() not in stopwords]
    res['keywords'] = keywords
    return res
    # indoor/outdoor
    if '실내' in t or '실내에서' in t or '비 오는' in t:
        res['indoor'] = True
    if '실외' in t or '야외' in t:
        res['indoor'] = False
    # free/paid
    if '무료' in t:
        res['free'] = True
    if '유료' in t:
        res['free'] = False
    # age
    age = parse_age(t)
    if isinstance(age, tuple):
        res['age_min'], res['age_max'] = age
    elif isinstance(age, int):
        res['age_min'] = age
        res['age_max'] = age
    # gender
    if '여아' in t or '여자' in t or '딸' in t:
        res['gender'] = 'female'
    if '남아' in t or '남자' in t or '아들' in t:
        res['gender'] = 'male'
    # date
    dt = parse_date(t)
    res['date'] = dt
    # location
    loc = parse_location(t)
    res['suburb'] = loc
    # keywords: extract remaining nouns-ish (naive)
    # remove matched phrases
    cleaned = re.sub(r'\d{1,4}[년월일./-]|\d{1,2}시|\d{1,2}분|\d{1,2}살|\b(오늘|내일|모레|주말|이번|다음)\b', '', t)
    # extract alphanumeric and Korean syllables as keywords
    words = re.findall(r'[A-Za-z0-9\uAC00-\uD7A3]+', cleaned)
    keywords = [w for w in words if len(w) > 1]
    # filter keywords
    keywords = [w for w in keywords if w.lower() not in stopwords]
    res['keywords'] = keywords
    return res


if __name__ == '__main__':
    samples = [
        '오클랜드에서 비 오는 토요일에 7살 여아가 좋아할 만한 실내 무료 행사 찾아줘',
        '이번 주 금요일, Flat Bush 근처에서 워크숍 있나?',
        '내일 North Shore에서 아이들과 갈 수 있는 박물관 이벤트 추천해줘',
        '3월 5일(금) 7살 남자아이를 위한 무료 체험',
    ]
    for s in samples:
        print('QUERY:', s)
        print(parse_query(s))
        print('---')
