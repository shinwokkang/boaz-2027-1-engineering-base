"""위키백과 시간별 조회수 파일을 받아서 한국어 문서만 남김.

    1시간치     python scripts/wiki_pageviews.py --start 2026-12-01
    하루치      python scripts/wiki_pageviews.py --start 2026-12-01 --hours 24
    Parquet로   python scripts/wiki_pageviews.py --start 2026-12-01 --hours 24 --format parquet

받는 파일 하나는 40~50MB쯤이고, 한국어만 남기면 훨씬 작아짐.
같은 와이파이에서 동시에 3개까지만 받을 수 있어서, 수업 전에 미리 받아두기.
"""
import argparse
import csv
import gzip
import os
import time
import zlib
from collections import Counter
from datetime import datetime, timedelta, timezone

import requests
import urllib3

from common import DATA, get, wiki_headers

BASE = "https://dumps.wikimedia.org/other/pageviews"
# ko는 PC, ko.m은 모바일. 둘을 합쳐서 셈
KOREAN = ("ko", "ko.m")
BROKEN = (EOFError, zlib.error, gzip.BadGzipFile, requests.RequestException,
          urllib3.exceptions.HTTPError)


def file_url(t):
    return f"{BASE}/{t:%Y}/{t:%Y-%m}/pageviews-{t:%Y%m%d}-{t:%H}0000.gz"


def read_korean(lines):
    """한 줄은 '도메인 제목 조회수 용량' 네 칸. 한국어 줄만 골라서 더함."""
    views = Counter()
    for line in lines:
        if not line.startswith(b"ko"):
            continue
        parts = line.decode("utf-8", errors="replace").rstrip("\n").split(" ")
        if len(parts) != 4 or parts[0] not in KOREAN:
            continue
        # '-'는 제목을 알 수 없는 요청
        if parts[1] == "-" or not parts[2].isdigit():
            continue
        # 파일에는 띄어쓰기가 _로 적혀 있음
        views[parts[1].replace("_", " ")] += int(parts[2])
    return views


def download(t, headers, tries=3):
    for n in range(1, tries + 1):
        r = get(file_url(t), headers=headers, stream=True)
        try:
            with r, gzip.GzipFile(fileobj=r.raw) as f:
                return read_korean(f)
        except BROKEN as e:
            if n == tries:
                raise SystemExit(f"받는 중에 계속 끊김: {file_url(t)}") from e
            print("  받다가 끊겨서 처음부터 다시 받음")
            time.sleep(2 ** n)


def save(views, t, path):
    """다 쓴 다음에 이름을 바꿈. 중간에 멈춰도 반쪽짜리 파일이 안 남음."""
    tmp = path.with_name(path.name + ".tmp")
    rows = views.most_common()
    if path.suffix == ".csv":
        with open(tmp, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["ended_at", "title", "views"])
            w.writerows((t.isoformat(), title, n) for title, n in rows)
    else:
        import pyarrow as pa
        import pyarrow.parquet as pq

        table = pa.table({
            "ended_at": pa.array([t] * len(rows), pa.timestamp("ms", tz="UTC")),
            "title": pa.array([title for title, _ in rows], pa.string()),
            "views": pa.array([n for _, n in rows], pa.int64()),
        })
        pq.write_table(table, tmp)
    os.replace(tmp, path)


def main():
    p = argparse.ArgumentParser(description="한국어 위키백과 조회수 받기")
    p.add_argument("--start", required=True,
                   help="받을 첫 파일의 시각 (UTC). 2026-12-01 또는 2026-12-01T09")
    p.add_argument("--hours", type=int, default=1, help="몇 시간치 받을지 (기본 1)")
    p.add_argument("--format", choices=["csv", "parquet"], default="csv")
    args = p.parse_args()

    try:
        start = datetime.fromisoformat(args.start).replace(
            minute=0, second=0, microsecond=0, tzinfo=timezone.utc)
    except ValueError:
        p.error("--start는 2026-12-01 또는 2026-12-01T09처럼 적기")
    if args.hours < 1:
        p.error("--hours는 1 이상이어야 함")

    headers = wiki_headers()
    out = DATA / "ko_views"
    out.mkdir(parents=True, exist_ok=True)

    for i in range(args.hours):
        t = start + timedelta(hours=i)
        path = out / f"ko_views_{t:%Y%m%d_%H}.{args.format}"
        if path.exists():
            print(f"{path.name} 이미 있어서 넘어감")
            continue
        views = download(t, headers)
        save(views, t, path)
        print(f"{path.name}  문서 {len(views):,}개, 조회수 {sum(views.values()):,}")


if __name__ == "__main__":
    main()
