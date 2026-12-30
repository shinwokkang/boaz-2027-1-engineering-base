"""위키백과에서 지금 일어나는 편집을 정해진 시간만큼 녹화함.

    10분 녹화       python scripts/wiki_edits.py --minutes 10
    한국어만        python scripts/wiki_edits.py --minutes 10 --wiki kowiki

한국어 위키백과만 고르면 기록이 적게 나옴. 기본은 전체를 받음.
사용자 이름과 편집 요약은 저장하지 않음.
"""
import argparse
import json
import time

import requests
import urllib3

from common import DATA, get, wiki_headers

URL = "https://stream.wikimedia.org/v2/stream/recentchange"
KEEP = ["id", "type", "wiki", "title", "namespace", "bot", "minor", "timestamp", "length"]
CUT = (requests.RequestException, urllib3.exceptions.HTTPError)


def events(response):
    """'id:'와 'data:' 줄을 모았다가 빈 줄이 나오면 기록 하나로 묶음."""
    event_id, data = None, []
    for line in response.iter_lines():
        line = line.decode("utf-8")
        if line.startswith("id:"):
            event_id = line[3:].strip()
        elif line.startswith("data:"):
            data.append(line[5:].strip())
        elif not line and data:
            yield event_id, "\n".join(data)
            data = []


def pick(change, wiki):
    # canary는 점검용 가짜 기록
    if change.get("meta", {}).get("domain") == "canary":
        return None
    if wiki and change.get("wiki") != wiki:
        return None
    return {k: change.get(k) for k in KEEP}


def main():
    p = argparse.ArgumentParser(description="실시간 편집 기록 녹화")
    p.add_argument("--minutes", type=float, default=10)
    p.add_argument("--wiki", help="kowiki처럼 하나만 고를 때")
    args = p.parse_args()
    if args.minutes <= 0:
        p.error("--minutes는 0보다 커야 함")

    headers = {**wiki_headers(), "Accept": "text/event-stream"}
    out = DATA / "wiki_edits"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"edits_{time.strftime('%Y%m%d_%H%M%S')}.jsonl"

    end = time.monotonic() + args.minutes * 60
    last_id, saved = None, 0
    with open(path, "w", encoding="utf-8") as f:
        while time.monotonic() < end:
            # 끊기면 마지막으로 받은 곳부터 이어서 받음
            if last_id:
                headers["Last-Event-ID"] = last_id
            try:
                with get(URL, headers=headers, stream=True) as r:
                    for event_id, data in events(r):
                        last_id = event_id or last_id
                        try:
                            row = pick(json.loads(data), args.wiki)
                        except ValueError:
                            row = None
                        if row:
                            f.write(json.dumps(row, ensure_ascii=False) + "\n")
                            saved += 1
                            if saved % 500 == 0:
                                print(f"  {saved:,}개 저장")
                        if time.monotonic() >= end:
                            break
            except CUT:
                pass
            if time.monotonic() < end:
                print("  연결이 끊겨서 이어서 받음")
                time.sleep(1)

    print(f"편집 기록 {saved:,}개: {path}")


if __name__ == "__main__":
    main()
