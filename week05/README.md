# 5주차 Airflow (2/10)

- **지난주에 남은 문제**: 집계는 되는데 매일 직접 돌려야 함.
- **이번 주 목표**: 수집과 집계를 이어서 매일 알아서 돌게 만들기.
- **끝나고 남는 문제**: 매일 알아서 돌긴 하는데 결과가 하루 늦음.

## 필수 개념 3개

| 개념 | 한 줄 설명 |
| --- | --- |
| DAG와 태스크 | 태스크는 할 일 하나, DAG는 할 일과 순서를 적어둔 것 |
| 재시도와 백필 | 실패한 일을 다시 해보는 것과, 빠진 날짜를 뒤늦게 채우는 것 |
| 두 번 돌려도 같은 결과 | 같은 날짜를 다시 돌려도 숫자가 두 배가 되지 않게 하는 것. 멱등성이라고 부름 |

## 켤 것

```bash
docker compose --profile week05 up -d airflow
```

## 데이터 받기

실습용 (위키백과)

```bash
python scripts/wiki_pageviews.py --start 2026-12-25 --hours 2 --format parquet
```

과제용 (Hacker News)

```bash
python scripts/hn_api.py --list newstories --count 100
```

## Airflow 화면

켜고 1~2분 뒤에 <http://localhost:8080> 열기. 로그인은 없음.

`week05/practice`에 넣은 파이썬 파일이 DAG로 올라옴. 화면에 나타나기까지 몇 분 걸릴 수 있음.

## 집계는 파이썬으로

이 컨테이너에는 Spark가 없음. 하루치는 양이 적어서 4주차 집계를 파이썬(pandas)으로 짧게 다시 씀. 이번 주는 Airflow에만 집중하기.

컨테이너 안에 이미 있는 것: `requests`, `pandas`, `pyarrow`. 받는 코드는 `/opt/airflow/scripts`, 데이터는 `/opt/airflow/data`에 있음.

## 알아둘 것

- 실습 날짜는 **2026-12-21 ~ 12-27**로 하기. 4주차에 나눠준 파일이 `data/ko_views/`에 있으면 `이미 있어서 넘어감`이라고 나오고, 인터넷 없이 하루치 24시간을 다 집계할 수 있음
- 다른 날짜는 1시간치 받는 데 10초쯤 걸림. 13명이 한꺼번에 받으면 와이파이가 막히니, 새 날짜를 받는 것은 발표자 화면으로만 보여주기
- 화면에서 직접 실행할 때 날짜(Logical date)를 비워두면 코드의 `ds`가 비어서 실패함. 날짜를 꼭 넣기
- 실패하면 기본으로 5분 뒤에 다시 해봄. 수업에서 재시도를 보여주려면 `retry_delay`를 10초로 줄이기
- 빠진 날짜 채우기(백필)

  ```bash
  docker compose --profile week05 exec airflow airflow backfill create --dag-id 이름 --from-date 2026-12-22 --to-date 2026-12-23
  ```

- 윈도우(WSL)나 리눅스에서 `Permission denied`가 나오면 `.env`의 `AIRFLOW_UID`를 채우고 다시 켜기
- Docker 메모리는 4GB 이상으로 잡아두기

## 예시

- 실습: 수집하고 집계하는 DAG를 만들고, 같은 날짜를 두 번 돌려서 결과가 같은지 확인하기
- 과제: Hacker News 수집을 매일 도는 작은 DAG 하나로 만들기

예시는 바꿔도 됨. 데이터셋은 바꾸지 않기.

## 폴더

- `practice/` 빈칸이 있는 실습 코드
- `solution/` 빈칸을 다 채운 완성 코드. 세션이 끝난 날 올리기

## 발표자가 채울 곳

- 발표자:
- 돌리는 방법:
- 막혔던 곳:
- 다음 주로 넘길 것:
