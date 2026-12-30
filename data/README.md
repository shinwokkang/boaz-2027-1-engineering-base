# 데이터 폴더

스크립트로 받은 파일이 여기에 저장됨. 이 안내문 말고는 GitHub에 올라가지 않음.

| 폴더 | 만드는 코드 | 들어 있는 것 |
| --- | --- | --- |
| `ko_views/` | `wiki_pageviews.py` | 한국어 위키백과 시간별 조회수 |
| `wiki_pages/` | `wiki_pages.py` | 문서 본문 원본 JSON |
| `wiki_edits/` | `wiki_edits.py` | 실시간 편집 기록 녹화 |
| `hn/` | `hn_archive.py` | Hacker News 한 달치 Parquet, 글만 뽑은 CSV |
| `hn_api/` | `hn_api.py` | Hacker News 글과 댓글 원본 |

## 조회수 파일의 열

| 열 | 뜻 |
| --- | --- |
| `ended_at` | 집계가 끝난 시각, UTC. 한국 시간은 9시간 더하기 |
| `title` | 문서 제목 |
| `views` | 그 1시간 동안의 조회수. PC와 모바일을 합친 값 |

## 알아둘 것

- 조회수 원본은 1시간에 40~50MB쯤. 한국어만 남기고 원본은 저장하지 않음
- Hacker News 글 모음은 2026년 8월 23일까지만 있음. 그 뒤의 글은 공식 API로 받기
- 글 모음의 `type`은 숫자임. 1 글, 2 댓글, 3 투표, 4 투표 항목, 5 채용
- 편집 기록에는 사용자 이름과 편집 요약을 저장하지 않음
