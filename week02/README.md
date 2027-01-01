# 2주차 SQL, 데이터 모델링 (1/20)

- **지난주에 남은 문제**: DB는 켰는데 파일이 통째로 들어가 있어서 바로 답이 안 나옴.
- **이번 주 목표**: 표를 문서와 조회수로 나누고, SQL로 많이 본 문서 10개 찾기.
- **끝나고 남는 문제**: 제목만 봐서는 무슨 내용인지, 왜 많이 봤는지 모름.

## 필수 개념 3개

| 개념 | 한 줄 설명 |
| --- | --- |
| OLTP와 OLAP | 한 건씩 자주 넣고 고치는 일과, 많은 줄을 한꺼번에 훑어서 계산하는 일 |
| 스타 스키마 | 숫자가 쌓이는 표를 가운데 두고 이름이나 날짜 같은 설명은 따로 떼어 붙이는 설계 |
| Parquet | 열 단위로 저장하는 파일 형식. 필요한 열만 읽을 때 CSV보다 유리함 |

## 켤 것

```bash
docker compose up -d db
```

## 데이터 받기

실습용 (위키백과)

```bash
python scripts/wiki_pageviews.py --start 2026-12-25 --hours 24
```

과제용 (Hacker News)

```bash
python scripts/hn_archive.py --month 2026-07 --csv
```

실습용은 1주차에 나눠준 `week01_02_ko_views_1day.zip`과 같은 파일임. 1주차에 넣어뒀으면 다시 안 받아도 됨. 직접 받으면 5분쯤 걸림.

## DB에 넣는 방법

받은 CSV 24개를 한 번에 넣음. 첫 줄(열 이름)은 빼고 넣는 명령임.

```bash
docker compose exec db psql -U postgres -c "CREATE TABLE IF NOT EXISTS raw_views (ended_at timestamptz, title text, views int)"
docker compose exec db psql -U postgres -c "TRUNCATE raw_views"
docker compose exec db psql -U postgres -c "\copy raw_views FROM PROGRAM 'tail -q -n +2 /data/ko_views/ko_views_20261225_*.csv' CSV"
```

66만 줄쯤 들어감.

## 알아둘 것

- 데이터를 많이 넣은 다음에는 `ANALYZE;`를 한 번 실행하기. 안 하면 같은 질의가 수십 배 느려질 수 있음. 직접 재봤을 때 40초와 0.7초
- 문서 표와 조회수 표로 나누는 데 30초쯤 걸림
- `ended_at`은 UTC이고 집계가 **끝난** 시각임. 한국 시간으로 보려면 9시간을 더하기
- `위키백과:대문`이나 `특수:검색`처럼 글이 아닌 것도 섞여 있음

## 예시

- 실습: 조회수를 문서 표와 조회수 표로 나누고, 많이 본 문서 10개 뽑기
- 과제: Hacker News 글로 요일별 글 수, 점수 높은 글, 많이 쓴 사이트 찾기

예시는 바꿔도 됨. 데이터셋은 바꾸지 않기.

## 폴더

- `practice/` 빈칸이 있는 실습 코드
- `solution/` 빈칸을 다 채운 완성 코드. 세션이 끝난 날 올리기

## 발표자가 채울 곳

- 발표자:
- 돌리는 방법:
- 막혔던 곳:
- 다음 주로 넘길 것:
