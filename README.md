# BOAZ 2027-1 엔지니어링 BASE

방학 BASE 1~6주차에서 같이 쓰는 저장소.

'지금 사람들은 무엇에 관심이 있는가'에 답하는 데이터 파이프라인을 매주 하나씩 붙여서 만듦.

| 주차 | 날짜 | 주제 | 켤 것 | 이미지 받는 용량 |
| --- | --- | --- | --- | --- |
| [1주차](week01) | 1/13 | 온보딩, Docker | `db` | 170MB |
| [2주차](week02) | 1/20 | SQL, 데이터 모델링 | `db` | |
| [3주차](week03) | 1/27 | 네트워크, API 수집 | `db` | |
| [4주차](week04) | 2/3 | Hadoop 개념, Spark | `spark` | 770MB |
| [5주차](week05) | 2/10 | Airflow | `airflow` | 610MB |
| [6주차](week06) | 2/17 | Kafka 기초 | `kafka` | 240MB |

네 가지를 모두 받으면 디스크를 6~7GB쯤 씀. 수업 전날까지 집에서 받아오기.

## 처음 한 번만

[Docker Desktop](https://www.docker.com/products/docker-desktop/)과 Python 3.10 이상이 필요함.

**1. 저장소를 내려받고 파이썬 가상환경 만들기**

맥, 리눅스

```bash
git clone https://github.com/shinwokkang/boaz-2027-1-engineering-base.git
cd boaz-2027-1-engineering-base
python3 -m venv .venv
source .venv/bin/activate
```

윈도우 (PowerShell)

```powershell
git clone https://github.com/shinwokkang/boaz-2027-1-engineering-base.git
cd boaz-2027-1-engineering-base
py -m venv .venv
.venv\Scripts\Activate.ps1
```

앞에 `(.venv)`가 붙으면 된 것. 터미널을 새로 열 때마다 마지막 줄을 다시 실행하기.

**2. 패키지 설치하고 설정 파일 만들기**

```bash
pip install -r requirements.txt
cp .env.example .env
```

`.env`를 열어서 비밀번호와 이름표(`WIKI_USER_AGENT`)를 채우기.

**3. DB 켜기**

```bash
docker compose up -d db
docker compose exec db pg_isready -U postgres
```

`accepting connections`라고 나오면 됨. 켠 직후에는 몇 초 걸릴 수 있음.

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
- 과제 정답은 올리지 않기. YB도 이 저장소를 봄

## 막혔을 때

| 나오는 말 | 할 일 |
| --- | --- |
| `Cannot connect to the Docker daemon` | Docker Desktop이 켜져 있는지 확인하기 |
| `port is already allocated` | 같은 포트를 쓰는 다른 프로그램이나 컨테이너 끄기. `docker ps`로 확인 |
| `.env의 WIKI_USER_AGENT에 본인 이름과 메일을 적고` | `.env`의 이름표를 본인 것으로 바꾸기. 예시 메일 그대로면 안 됨 |
| `상태 코드 429, N초 뒤에 다시 시도` | 잠깐 많이 부른 것. 기다리면 알아서 이어감 |
| `상태 코드 404, 주소나 날짜를 확인하기` | 아직 안 올라온 시각이나 달. 더 예전 날짜로 해보기 |
| 비밀번호를 바꿨는데 DB에 안 들어가짐 | 처음 켤 때의 비밀번호가 남아 있음. `docker compose down -v`로 지우고 다시 켜기. 넣어둔 데이터도 지워짐 |

## 데이터 출처

- 위키백과 조회수: [Wikimedia Pageviews](https://dumps.wikimedia.org/other/pageviews/readme.html), CC0
- 위키백과 본문: [한국어 위키백과](https://ko.wikipedia.org), CC BY-SA
- Hacker News 글 모음: [open-index/hacker-news](https://huggingface.co/datasets/open-index/hacker-news), ODC-By
- Hacker News API: [HackerNews/API](https://github.com/HackerNews/API)
