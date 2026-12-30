"""Hacker News 글 모음에서 한 달치를 받음. 1, 2, 4주차 과제용.

    한 달치 받기            python scripts/hn_archive.py --month 2026-07
    글 1,000건만 CSV로      python scripts/hn_archive.py --month 2026-07 --csv 1000

한 달 파일은 100~160MB쯤. 2026년 8월은 23일까지만 있고 그 뒤는 없음.
그 뒤의 글이 필요하면 hn_api.py 쓰기.
"""
import argparse
import csv
import os
import re

import pyarrow.parquet as pq
import requests
import urllib3

from common import DATA, get

BASE = "https://huggingface.co/datasets/open-index/hacker-news/resolve/main/data"
# type 숫자: 1 글, 2 댓글, 3 투표, 4 투표 항목, 5 채용
STORY = 1
COLUMNS = ["id", "type", "deleted", "dead", "time", "title", "url", "score", "descendants"]


def download(month, path):
    r = get(f"{BASE}/{month[:4]}/{month}.parquet", stream=True)
    total = int(r.headers.get("Content-Length", 0))
    tmp = path.with_name(path.name + ".tmp")
    done, shown = 0, 0
    try:
        with r, open(tmp, "wb") as f:
            for chunk in r.iter_content(1024 * 1024):
                f.write(chunk)
                done += len(chunk)
                if done - shown >= 20_000_000:
                    shown = done
                    print(f"  {done / 1e6:.0f}MB" + (f" / {total / 1e6:.0f}MB" if total else ""))
    except (requests.RequestException, urllib3.exceptions.HTTPError) as e:
        tmp.unlink(missing_ok=True)
        raise SystemExit("받다가 끊김. 다시 실행하기") from e
    if total and done != total:
        tmp.unlink(missing_ok=True)
        raise SystemExit("파일이 다 안 받아짐. 다시 실행하기")
    os.replace(tmp, path)


def stories(path):
    """지워졌거나 제목이 없는 것은 빼고 글만 돌려줌."""
    for batch in pq.ParquetFile(path).iter_batches(columns=COLUMNS):
        for row in batch.to_pylist():
            if row["type"] == STORY and row["title"] and not row["deleted"] and not row["dead"]:
                yield row


def main():
    p = argparse.ArgumentParser(description="Hacker News 한 달치 받기")
    p.add_argument("--month", required=True, help="2026-07처럼 적기")
    p.add_argument("--csv", type=int, metavar="N", help="글 N건을 CSV로도 저장")
    args = p.parse_args()
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", args.month):
        p.error("--month는 2026-07처럼 적기")
    if args.csv is not None and args.csv < 1:
        p.error("--csv는 1 이상이어야 함")

    out = DATA / "hn"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{args.month}.parquet"
    if path.exists():
        print(f"{path.name} 이미 있어서 안 받음")
    else:
        download(args.month, path)
    print(f"{pq.ParquetFile(path).metadata.num_rows:,}줄: {path}")

    if args.csv:
        csv_path = out / f"stories_{args.month}_{args.csv}.csv"
        n = 0
        with open(csv_path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "created_at", "title", "url", "score", "comments"])
            for row in stories(path):
                w.writerow([row["id"], row["time"].isoformat(), row["title"],
                            row["url"], row["score"], row["descendants"]])
                n += 1
                if n == args.csv:
                    break
        print(f"글 {n:,}건: {csv_path}")


if __name__ == "__main__":
    main()
