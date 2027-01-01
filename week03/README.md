# 3주차 네트워크, API 수집 (1/27)

- **지난주에 남은 문제**: 많이 본 문서의 제목은 나오는데 무슨 내용인지 모름.
- **이번 주 목표**: 많이 본 문서 50개의 본문을 API로 받아서 원본 그대로 저장하기.
- **끝나고 남는 문제**: 본문까지 모으니 양이 확 늘어서, 하나씩 처리하면 너무 오래 걸림.

## 필수 개념 3개

| 개념 | 한 줄 설명 |
| --- | --- |
| 요청과 응답 | 주소로 요청을 보내면 상태 코드와 내용이 돌아옴. 200은 성공, 404는 없는 주소, 429는 너무 많이 부른 것 |
| 나눠 받기와 재시도 | 한 번에 다 안 주면 나눠 받고, 실패하면 기다리는 시간을 늘려가며 다시 부르기 |
| 원본 보관 | 받은 JSON은 고치지 않고 그대로 저장하고, 정리는 그다음에 하기 |

## 켤 것

```bash
docker compose up -d db
```

## 데이터 받기

실습용 (위키백과)

```bash
python scripts/wiki_pages.py --titles "서울특별시|축구"
```

과제용 (Hacker News)

```bash
python scripts/hn_api.py --list topstories --count 30 --comments 5
```

받을 제목을 2주차 DB에서 뽑으려면 결과를 파일로 저장한 다음 꺼내오기. `-At`을 붙이면 제목만 나옴.

```bash
docker compose exec db psql -U postgres -At -o /tmp/titles.txt -c "여기에 SQL"
docker compose cp db:/tmp/titles.txt data/titles.txt
python scripts/wiki_pages.py --file data/titles.txt
```

## 알아둘 것

- 없는 주소를 부르면 위키백과는 404, Hacker News는 401이 나옴. 상태 코드는 서버가 정하는 것이라 다를 수 있음
- `.env`의 `WIKI_USER_AGENT`에 본인 이름과 메일을 꼭 적기. 이름표가 없으면 1분에 10번까지만 되고, 같은 와이파이를 쓰는 사람끼리 나눠 씀
- 한도는 바뀔 수 있으니 수업 전에 [공식 문서](https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits) 확인하기
- `scripts/wiki_pages.py`는 완성된 코드임. 수업에서는 YB가 직접 만들어보게 하고, 이 파일은 예비 응답을 받아둘 때 쓰기

## 예시

- 실습: 많이 본 문서의 본문을 받아서 JSON 파일로 저장하고, 일부러 틀린 주소를 불러서 상태 코드 확인하기
- 과제: Hacker News에서 점수 높은 글과 댓글을 받아서 원본 저장하기

예시는 바꿔도 됨. 데이터셋은 바꾸지 않기.

## 폴더

- `practice/` 빈칸이 있는 실습 코드
- `solution/` 빈칸을 다 채운 완성 코드. 세션이 끝난 날 올리기

## 발표자가 채울 곳

- 발표자:
- 돌리는 방법:
- 막혔던 곳:
- 다음 주로 넘길 것:
