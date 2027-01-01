"""데이터를 받는 스크립트가 같이 쓰는 함수."""
import os
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# 연결을 한 번 열어두고 계속 씀. 여러 번 부를 때 빨라짐
session = requests.Session()

# 잠깐 기다렸다가 다시 해볼 만한 응답
RETRY_STATUS = {429, 500, 502, 503, 504}


def load_env():
    """.env에 적은 값을 읽음. 이미 있는 환경 변수는 그대로 둠."""
    path = ROOT / ".env"
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip("'\""))


def wiki_headers():
    """위키백과에 보낼 이름표. 연락처가 없으면 멈춤."""
    load_env()
    name = os.environ.get("WIKI_USER_AGENT", "").strip()
    has_contact = "@" in name or "http" in name
    if not name or not has_contact or "example.com" in name:
        sys.exit(".env의 WIKI_USER_AGENT에 본인 이름과 메일을 적고 다시 실행하기")
    if not name.isascii():
        sys.exit("WIKI_USER_AGENT는 영어로 적기. 한글은 요청에 담을 수 없음")
    return {"User-Agent": name}


def get(url, params=None, headers=None, stream=False, tries=5):
    """요청을 보내고, 실패하면 1, 2, 4, 8초씩 늘려가며 다시 해봄."""
    for n in range(1, tries + 1):
        wait = 2 ** (n - 1)
        try:
            r = session.get(
                url, params=params, headers=headers, stream=stream, timeout=(10, 60)
            )
        except (requests.ConnectionError, requests.Timeout) as e:
            reason = type(e).__name__
        else:
            if r.ok:
                return r
            if r.status_code not in RETRY_STATUS:
                sys.exit(f"상태 코드 {r.status_code}, 주소나 날짜를 확인하기: {url}")
            reason = f"상태 코드 {r.status_code}"
            # 서버가 기다릴 시간을 알려주면 그 시간을 따름
            retry_after = r.headers.get("Retry-After", "")
            if retry_after.isdigit():
                wait = int(retry_after)
            r.close()
        if n == tries:
            sys.exit(f"{tries}번 해봤지만 실패함 ({reason}): {url}")
        print(f"  {reason}, {wait}초 뒤에 다시 시도 ({n}/{tries})")
        time.sleep(wait)
