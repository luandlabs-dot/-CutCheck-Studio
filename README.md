# CutCheck Studio — AI Film Continuity Review Agent

AI에이전트서비스개발 기말과제용 로컬 Python 웹 애플리케이션입니다.

## 실행

Python 3.10 이상에서 다음 명령을 실행합니다.

```bash
python CutCheck.py
```

로컬 브라우저가 열리며, 기본적으로 외부 API 없이 작동합니다. 종료는 터미널에서 Ctrl+C를 누릅니다.

## 테스트

```bash
python -m unittest test_cutcheck.py -v
```

## 주요 기능

- 아이디어로 6컷 촬영안 생성
- 컷별 길이와 의상·소품 연속성 검수
- 검수 결과에 따라 촬영안 수정 및 프롬프트 생성
- 브라우저에서 컷 구성·시각화·프로젝트 저장
- 선택형 OpenAI API 연동: 사용자가 `OPENAI_API_KEY` 환경변수를 별도로 설정한 경우에만 활성화되며 비용이 발생할 수 있음

## 주의

테스트는 로컬 핵심 기능을 대상으로 합니다. 실제 외부 API 연동, 전체 브라우저 호환성, 모든 예외 상황 및 Pro PPT의 과거 테스트 수치를 보증하지 않습니다. 비밀키는 저장소에 업로드하지 마세요.
