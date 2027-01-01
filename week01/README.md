# 1주차 온보딩, Docker (1/13)

- **지난주에 남은 문제**: 사람마다 노트북 설정이 달라서, 같은 코드를 돌려도 누구는 되고 누구는 안 됨.
- **이번 주 목표**: 데이터 엔지니어가 하는 일을 알고, 모두 같은 환경에서 DB를 켜기.
- **끝나고 남는 문제**: DB는 켰는데 파일이 통째로 들어가 있어서 '어제 많이 본 문서'를 물어도 바로 답이 안 나옴.

## 필수 개념 3개

| 개념 | 한 줄 설명 |
| --- | --- |
| 데이터 엔지니어가 하는 일 | 데이터를 모으고, 저장하고, 계산해서 다른 사람이 바로 쓸 수 있게 넘기는 일 |
| 이미지와 컨테이너 | 이미지는 실행에 필요한 파일을 묶어둔 것, 컨테이너는 그 이미지를 실제로 켠 것 |
| compose와 볼륨 | compose는 켤 컨테이너를 파일에 적어두는 방식, 볼륨은 컨테이너를 지워도 남는 저장 공간 |

## 켤 것

```bash
docker compose up -d db
```

## 데이터 받기

실습용 (위키백과)

```bash
python scripts/wiki_pageviews.py --start 2026-12-25
```

수업에서는 카페에 올라온 `week01_02_ko_views_1day.zip`을 쓰기. 압축을 풀어서 나온 `ko_views` 폴더를 `data/` 안에 넣으면 됨. 모두 같은 와이파이에서 한꺼번에 받으면 막힘.

과제용 (Hacker News)

```bash
python scripts/hn_archive.py --month 2026-07 --csv 1000
```

## DB에 넣는 방법

받아둔 파일은 컨테이너 안에서 `/data`로 보임.

```bash
docker compose exec db psql -U postgres -c "CREATE TABLE raw_views (ended_at timestamptz, title text, views int)"
docker compose exec db psql -U postgres -c "\copy raw_views FROM '/data/ko_views/ko_views_20261225_00.csv' CSV HEADER"
docker compose exec db psql -U postgres -c "SELECT count(*) FROM raw_views"
```

## 예시

- 실습: 1시간치 조회수 파일을 Postgres에 넣고 몇 줄인지 세보기
- 과제: Hacker News 글 1,000건을 같은 방법으로 Postgres에 넣기

예시는 바꿔도 됨. 데이터셋은 바꾸지 않기.

## 폴더

- `practice/` 빈칸이 있는 실습 코드
- `solution/` 빈칸을 다 채운 완성 코드. 세션이 끝난 날 올리기

## 발표자가 채울 곳

- 발표자:
- 돌리는 방법:
- 막혔던 곳:
- 다음 주로 넘길 것:
