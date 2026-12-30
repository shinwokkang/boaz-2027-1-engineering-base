# BOAZ 2027-1 엔지니어링 BASE

방학 BASE 1~6주차에서 같이 쓰는 저장소.

'지금 사람들은 무엇에 관심이 있는가'에 답하는 데이터 파이프라인을 매주 하나씩 붙여서 만듦.

| 주차 | 날짜 | 주제 | 켤 것 |
| --- | --- | --- | --- |
| [1주차](week01) | 1/13 | 온보딩, Docker | `db` |
| [2주차](week02) | 1/20 | SQL, 데이터 모델링 | `db` |
| [3주차](week03) | 1/27 | 네트워크, API 수집 | `db` |
| [4주차](week04) | 2/3 | Hadoop 개념, Spark | `spark` |
| [5주차](week05) | 2/10 | Airflow | `airflow` |
| [6주차](week06) | 2/17 | Kafka 기초 | `kafka` |

## 처음 한 번만

[Docker Desktop](https://www.docker.com/products/docker-desktop/)과 Python 3.10 이상이 필요함.

1. 이 저장소를 내려받기
2. `.env.example`을 `.env`로 복사하고 비밀번호와 이름표 채우기
3. 파이썬 패키지 설치하고 DB 켜기

```bash
cp .env.example .env
pip install -r requirements.txt
docker compose up -d db
```

DB가 켜졌는지 확인하기. `ready`가 들어간 줄이 나오면 됨.

```bash
docker compose exec db pg_isready -U postgres
```

이미지가 커서 수업 전에 집에서 받아오는 것이 좋음. 주차별 README의 '켤 것'을 미리 한 번 실행해보면 됨.

## 데이터셋

| 구분 | 데이터 | 받는 코드 | 주차 |
| --- | --- | --- | --- |
| 실습 | 위키백과 시간별 조회수 | `scripts/wiki_pageviews.py` | 1, 2, 4, 5 |
| 실습 | 위키백과 문서 본문 | `scripts/wiki_pages.py` | 3, 4 |
| 실습 | 위키백과 실시간 편집 기록 | `scripts/wiki_edits.py` | 6 |
| 과제 | Hacker News 글 모음 | `scripts/hn_archive.py` | 1, 2, 4 |
| 과제 | Hacker News 공식 API | `scripts/hn_api.py` | 3, 5, 6 |

실습과 과제는 꼭 이 데이터셋으로 만들기. 매주 지난주 결과에서 이어서 하기 때문에 바꾸면 다음 주가 막힘.

받은 파일은 `data/`에 저장되고 GitHub에는 올라가지 않음. 자세한 내용은 [data/README.md](data/README.md)에 있음.

## 발표자가 올리는 방법

- 맡은 주차 폴더만 고치기
- 실습 코드는 `practice/`, 완성 코드는 `solution/`
- 완성 코드는 세션이 끝난 날 올리기. 다음 주 실습이 여기서 시작함
- 그 주 README 맨 아래 '발표자가 채울 곳' 채우기
- `.env`와 데이터 파일은 올리지 않기

## 데이터 출처

- 위키백과 조회수: [Wikimedia Pageviews](https://dumps.wikimedia.org/other/pageviews/readme.html), CC0
- 위키백과 본문: [한국어 위키백과](https://ko.wikipedia.org), CC BY-SA
- Hacker News 글 모음: [open-index/hacker-news](https://huggingface.co/datasets/open-index/hacker-news), ODC-By
- Hacker News API: [HackerNews/API](https://github.com/HackerNews/API)
