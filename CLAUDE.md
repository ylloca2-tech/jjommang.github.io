# 외우지마 수학 (YouTube 채널 제작 프로젝트)

이 저장소에서 작업을 시작하면 **이 파일과 `math-viz/MANIFEST.md`를 먼저 읽는다.**
사용자와는 한국어로 대화한다.

## 프로젝트 한 줄 요약
중학 수학 공식을 외우지 않고 **그림(애니메이션)으로 이해**하게 만드는 유튜브 채널.
"선행 전에 먼저 보는 개념 영상"으로 포지셔닝한다.

## 확정된 결정
| 항목 | 결정 |
|---|---|
| 채널 이름 | **외우지마 수학** (후보: 보이는 수학, 수학의 왜. 최종 확정 전 중복 확인 필요) |
| 대상 | 중학생 + 학부모 + 외우기만 했던 어른. 초등생 주 대상은 피한다(유튜브 "아동용" 제한) |
| 범위 | 중학교 수학(2022 개정 교육과정) → 이후 고1 공통수학 |
| 영상 형식 | 본편 5~8분 + 쇼츠 30~60초 2~3개 |
| 영상 구성 | 질문 → 시각화 → 공식 연결 → 예제 3개(보여주기·같이 하기·혼자 하기) → 한 줄 정리 |
| 디자인 | **1번 "미드나잇 모던"** (`math-viz/theme.py`) |
| 제목 | `[중1] 궁금증 문장` 형식. 대괄호는 [중1][중2][중3]만 |
| 표현 | "선행학습"보다 "예비 중1", "미리 보는 개념". 과장 표현 금지 |
| 언어 | 한국어 우선, 이후 영어 자막/더빙 |

## 파일 구조
```
math-viz/
  MANIFEST.md        제작 가이드(스타일, 규칙, 피드백 기록) ← 영상 만들기 전 필독
  CURRICULUM.md      30편 커리큘럼, 제목, 재생목록 구성
  theme.py           공통 디자인(폰트, 색, 배경, 자막, 블록)
  ep01_square/       EP01 (a+b)² (2D, 완성)
  ep02_pyramid/      EP02 뿔의 부피 1/3 (3D, 완성. 3D 품질은 Three.js로 개선 예정)
  styles/            디자인 시안 10종
```

## 작업 환경 준비 (새 PC에서 처음 한 번)
1. Python 3.10+ 설치 후 `pip install manim`
   - Windows: 보통 바로 설치됨. 안 되면 https://docs.manim.community 설치 안내 참고
   - Mac: `brew install py3cairo ffmpeg pango pkg-config` 후 `pip install manim`
2. **Pretendard 폰트 설치**: https://github.com/orioncactus/pretendard 에서 받아 설치
3. ffmpeg 설치 (Windows: `winget install ffmpeg`, Mac: `brew install ffmpeg`)
4. 렌더링 확인: `cd math-viz/ep01_square && manim -ql scenes.py S1Hook`

## 작업 방식
- 참고 영상(YouTube 등)은 브라우저로 직접 열어서 그래픽을 확인한다. **그대로 베끼지 않고** 스타일만 참고해서 우리 색·폰트로 새로 만든다.
- 영상을 만들면 저화질(-ql)로 먼저 확인 → 프레임 캡처로 겹침·잘림 점검 → 고화질(-qh) 렌더링.
- 사용자 피드백은 받는 즉시 `math-viz/MANIFEST.md`의 "피드백 기록"에 추가한다.
