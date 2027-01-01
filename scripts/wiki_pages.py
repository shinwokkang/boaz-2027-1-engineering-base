"""위키백과 문서 본문을 받아서 받은 그대로 저장함.

    python scripts/wiki_pages.py --titles "서울특별시|축구"
    python scripts/wiki_pages.py --file titles.txt      (한 줄에 제목 하나)

정리는 하지 않음. 원본이 있어야 정리하는 코드를 고쳐도 다시 안 받아도 됨.
여기서 나온 파일을 API가 막혔을 때 쓸 예비 파일로 써도 됨.
"""
import argparse
import time
from pathlib import Path

from common import DATA, get, wiki_headers

URL = "https://ko.wikipedia.org/w/api.php"
# 제목은 한 번에 50개까지 물어볼 수 있음
BATCH = 50


def fetch(titles, headers):
    """양이 많으면 나눠서 줌. continue가 없을 때까지 이어서 받음."""
    params = {
        "action": "query",
        "prop": "revisions",
        "rvprop": "ids|timestamp|content",
        "rvslots": "main",
        "titles": "|".join(titles),
        "redirects": 1,
        "format": "json",
        "formatversion": 2,
    }
    more = {}
    while more is not None:
        r = get(URL, params={**params, **more}, headers=headers)
        body = r.json()
        if "error" in body:
            raise SystemExit(f"API가 거절함: {body['error'].get('info')}")
        yield r.content, body
        more = body.get("continue")


def main():
    p = argparse.ArgumentParser(description="위키백과 본문 받기")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--titles", help="제목을 |로 이어서 적기")
    g.add_argument("--file", type=Path, help="제목이 한 줄에 하나씩 있는 파일")
    args = p.parse_args()

    if args.titles:
        raw = args.titles.split("|")
    else:
        raw = args.file.read_text(encoding="utf-8-sig").splitlines()
    # 빈 줄과 겹치는 제목은 빼고 순서는 지킴
    titles = list(dict.fromkeys(t.strip() for t in raw if t.strip()))
    if not titles:
        p.error("받을 제목이 없음")

    headers = wiki_headers()
    out = DATA / "wiki_pages" / time.strftime("%Y%m%d_%H%M%S")
    out.mkdir(parents=True, exist_ok=True)

    count, got, missing = 0, set(), []
    for i in range(0, len(titles), BATCH):
        for content, body in fetch(titles[i:i + BATCH], headers):
            count += 1
            (out / f"response_{count:03d}.json").write_bytes(content)
            for page in body.get("query", {}).get("pages", []):
                if page.get("missing") or page.get("invalid"):
                    missing.append(page.get("title"))
                elif page.get("revisions"):
                    got.add(page["title"])
            time.sleep(0.5)

    print(f"본문 {len(got)}개를 파일 {count}개에 저장함: {out}")
    if missing:
        print("없는 제목:", ", ".join(dict.fromkeys(missing)))


if __name__ == "__main__":
    main()
