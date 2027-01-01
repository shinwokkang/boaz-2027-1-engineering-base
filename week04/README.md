# 4주차 Hadoop 개념, Spark (2/3)

- **지난주에 남은 문제**: 본문까지 모으니 양이 확 늘어남. 조회수만 해도 하루치가 압축된 상태로 1GB쯤 됨.
- **이번 주 목표**: 한국어 문서 일주일치 조회수를 Spark로 집계하고, 프로젝트 1 시작하기.
- **끝나고 남는 문제**: 매일 직접 돌려야 해서, 하루 까먹으면 그날 결과가 비어버림.

## 필수 개념 3개

| 개념 | 한 줄 설명 |
| --- | --- |
| 나눠서 계산하기 | 큰 파일을 조각내서 여러 군데서 동시에 계산하고 합치는 방식 |
| DataFrame과 늦은 실행 | 할 일을 모아뒀다가 결과를 보여달라고 할 때 한꺼번에 계산함 |
| 셔플 | 같은 문서끼리 모으려고 조각 사이에서 데이터를 옮기는 것. 느려지는 원인인 경우가 많음 |

## 켤 것

```bash
docker compose --profile week04 up -d spark
```

## 데이터 받기

실습용 (위키백과)

```bash
python scripts/wiki_pageviews.py --start 2026-12-25 --hours 24 --format parquet
```

과제용 (Hacker News)

```bash
python scripts/hn_archive.py --month 2026-05
python scripts/hn_archive.py --month 2026-06
python scripts/hn_archive.py --month 2026-07
```

## Spark로 들어가는 방법

```bash
# 한 줄씩 쳐보기
docker compose --profile week04 exec spark /opt/spark/bin/pyspark

# 파일로 돌리기
docker compose --profile week04 exec spark /opt/spark/bin/spark-submit week04/practice/파일이름.py
```

돌고 있는 동안 <http://localhost:4040>에서 Spark UI를 볼 수 있음.

실습에는 **일주일치**(2026-12-21 ~ 12-27, 파일 168개)를 씀. 직접 받으면 30분쯤 걸려서 세션 대표가 나눠줌. 압축을 풀어서 `data/ko_views/`에 넣기. 위 명령은 하루치만 받을 때 쓰는 것.

`data/`에서 읽을 때 경로는 `data/ko_views/*.parquet`처럼 적음. CSV와 섞여 있으니 `*.parquet`를 꼭 붙이기.

## 알아둘 것

- Hacker News에는 깨진 주소가 섞여 있어서 `parse_url`을 쓰면 프로그램이 멈춤. `try_parse_url`이나 정규식(`regexp_extract`)을 쓰기
- 글만 보려면 `type = 1`, 지워진 것을 빼려면 `dead = 0`과 `deleted = 0`

## 예시

- 실습: 한국어 일주일치 조회수를 문서별로 합치기
- 과제: Hacker News 글 3개월치로 같은 집계 해보기

예시는 바꿔도 됨. 데이터셋은 바꾸지 않기.

## 폴더

- `practice/` 빈칸이 있는 실습 코드
- `solution/` 빈칸을 다 채운 완성 코드. 세션이 끝난 날 올리기

## 발표자가 채울 곳

- 발표자:
- 돌리는 방법:
- 막혔던 곳:
- 다음 주로 넘길 것:
