# 6주차 Kafka 기초 (2/17)

- **지난주에 남은 문제**: 매일 알아서 돌긴 하는데 결과가 하루 늦음.
- **이번 주 목표**: 위키백과에서 지금 일어나는 편집을 Kafka로 받아서 쌓기.
- **끝나고 남는 문제**: 실시간 기록이 들어오긴 하는데 쌓이기만 함.

## 필수 개념 3개

| 개념 | 한 줄 설명 |
| --- | --- |
| 토픽과 파티션 | 토픽은 기록을 종류별로 모아두는 곳, 파티션은 토픽을 여러 조각으로 나눈 것 |
| 프로듀서와 컨슈머 | 기록을 넣는 쪽과 읽어가는 쪽. 서로 몰라도 되고 속도가 달라도 됨 |
| 오프셋 | 파티션 안에서 몇 번째 기록인지 나타내는 번호. 껐다 켜도 이어서 읽을 수 있음 |

## 켤 것

```bash
docker compose --profile week06 up -d kafka
```

## 데이터 받기

실습용 (위키백과)

```bash
python scripts/wiki_edits.py --minutes 10
```

과제용 (Hacker News)

```bash
python scripts/hn_api.py --list newstories --count 100
```

## Kafka가 켜졌는지 확인

```bash
docker compose --profile week06 exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --create --topic wiki-edits --partitions 3
docker compose --profile week06 exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --list
```

파이썬에서는 `kafka-python`으로 `localhost:9092`에 연결함. `requirements.txt`에 들어 있음.

어디까지 읽었는지 보기

```bash
docker compose --profile week06 exec kafka /opt/kafka/bin/kafka-consumer-groups.sh --bootstrap-server localhost:9092 --describe --group 그룹이름
```

## 알아둘 것

- 실시간 연결은 발표자 노트북에서만 하고, 나머지는 녹화한 파일을 자기 Kafka로 흘려보내기
- 컨테이너를 멈췄다 켜는 것은 괜찮지만, 지우면 쌓아둔 기록도 사라짐
- 녹화하다 연결이 끊겼다 이어지면 같은 기록이 몇 개 겹칠 수 있음. 나눠주는 파일에도 22,525개 중 3개가 겹쳐 있음
- 한국어 위키백과 편집만 고르면 10분에 200개쯤이라 적음. 실습은 전체 언어로 하는 것이 나음

## 예시

- 실습: 편집 기록을 Kafka에 넣고, 읽던 프로그램을 껐다 켜서 이어 읽는지 확인하기
- 과제: Hacker News 새 글 100개를 Kafka에 넣고, 껐다 켜서 이어 읽는지 확인하기

예시는 바꿔도 됨. 데이터셋은 바꾸지 않기.

## 폴더

- `practice/` 빈칸이 있는 실습 코드
- `solution/` 빈칸을 다 채운 완성 코드. 세션이 끝난 날 올리기

## 발표자가 채울 곳

- 발표자:
- 돌리는 방법:
- 막혔던 곳:
- 다음 주로 넘길 것:
