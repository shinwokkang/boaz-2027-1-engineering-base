"""Hacker News 공식 API로 글을 받아서 받은 그대로 저장함. 3, 5, 6주차 과제용.

    새 글 100개             python scripts/hn_api.py --list newstories --count 100
    인기 글과 댓글          python scripts/hn_api.py --list topstories --count 30 --comments 5

한 줄에 글 하나씩 저장함(JSONL). 인증 없이 쓸 수 있음.
"""
import argparse
import time

from common import DATA, get

BASE = "https://hacker-news.firebaseio.com/v0"


def item(item_id):
    """지워진 글은 null로 옴."""
    r = get(f"{BASE}/item/{item_id}.json")
    return r.text.strip(), r.json()


def main():
    p = argparse.ArgumentParser(description="Hacker News 글 받기")
    p.add_argument("--list", default="newstories",
                   choices=["newstories", "topstories", "beststories"])
    p.add_argument("--count", type=int, default=100, help="글 개수 (기본 100)")
    p.add_argument("--comments", type=int, default=0, help="글마다 받을 댓글 개수")
    args = p.parse_args()
    if args.count < 1 or args.comments < 0:
        p.error("--count는 1 이상, --comments는 0 이상이어야 함")

    out = DATA / "hn_api"
    out.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d_%H%M%S")
    ids = get(f"{BASE}/{args.list}.json").json()[:args.count]

    kids, n = [], 0
    path = out / f"{args.list}_{stamp}.jsonl"
    with open(path, "w", encoding="utf-8") as f:
        for i, story_id in enumerate(ids, 1):
            text, story = item(story_id)
            if story:
                f.write(text + "\n")
                n += 1
                kids += story.get("kids", [])[:args.comments]
            if i % 25 == 0:
                print(f"  {i}/{len(ids)}")
            time.sleep(0.05)
    print(f"글 {n}개: {path}")

    if args.comments:
        n = 0
        path = out / f"comments_{stamp}.jsonl"
        with open(path, "w", encoding="utf-8") as f:
            for comment_id in kids:
                text, comment = item(comment_id)
                if comment:
                    f.write(text + "\n")
                    n += 1
                time.sleep(0.05)
        print(f"댓글 {n}개: {path}")


if __name__ == "__main__":
    main()
