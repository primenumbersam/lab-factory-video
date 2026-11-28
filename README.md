# lab-factory-video

> 상태: 실험 및 프로토타입(WIP, Work In Progress) 단계. 완성된 패키지가 아니며 파이프라인별 샘플과 에셋(Assets)을 검증하는 저장소.

AI 코딩 에이전트와 HTML-to-Video 프레임워크(HyperFrames)를 결합하여 문제 풀이(Solver) 및 개념 설명(Explainer) 영상을 자동 생성하는 실험 저장소.

## 구현 현황 (Status)

| 구분 | 상태 | 설명 |
| --- | --- | --- |
| exam-solver | 샘플 구현 완료 | 평가원 수학 기출문제(2022학년도 6월 11번) 시험지 배경 + 펜 필기 모션 + KaTeX 수식 MP4 렌더링 |
| tts-sample | 샘플 구현 완료 | Microsoft Edge TTS(`edge-tts`) 한국어 여성 음성 MP3 변환 스크립트 |
| gemini-notebook | 참고 샘플 | Gemini NotebookLM 웹 인터페이스에서 생성한 상품 광고 영상 샘플 |
| concept-explainer | 구상 단계 (Planned) | Wikipedia 등 웹 문서 Markdown 변환 + Edge TTS 내레이션 + HyperFrames 영상 자동 생성 |

## 디렉토리 구조 (Directory Structure)

```text
lab-factory-video/
├── exam-solver-sample/          # 평가원 수학 11번 풀이 영상 샘플 (HyperFrames)
│   ├── index.html               # 1080x1920 컴포지션(Composition) 및 GSAP 타임라인
│   ├── assets/                  # 시험지 2페이지 PNG, 필기 배경음(pen_writing.mp3)
│   ├── katex/                   # 오프라인 수식 렌더링용 KaTeX 번들
│   └── renders/
│       └── kice-2021-06-q11.mp4 # 렌더링된 최종 MP4 샘플 (24초, 1080x1920)
├── assets/
│   ├── audio/                   # 샘플 오디오 (pen_writing.mp3, ms-edge.mp3, google-gtts.mp3)
│   ├── math/                    # 기출문제 원본 (kice-2021-06.pdf, .md, .json)
│   └── generate_tts.py          # Edge TTS 음성 생성 스크립트
├── gemini-notebook/             # Gemini NotebookLM 생성 결과물 샘플
├── requirements.txt             # Python 의존성 (edge-tts)
└── README.md
```

## 샘플 실행 및 렌더링 (Quickstart)

### 1. exam-solver-sample 렌더링 (HyperFrames)

사전 요구사항: Node.js v22+, FFmpeg

```bash
cd exam-solver-sample

# 컴포지션 문법 검사 (Lint)
npx hyperframes lint

# 주요 프레임 스냅샷 캡처
npx hyperframes snapshot --at 0,13,23.6

# MP4 렌더링 (1080x1920, 30fps)
npx hyperframes render --workers 4 -o renders/kice-2021-06-q11.mp4
```

### 2. 한국어 TTS 생성 (Edge TTS)

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python assets/generate_tts.py
```

실행 결과는 `assets/audio/ms-edge.mp3`에 저장된다.

## 향후 계획 (Roadmap)

- `concept-explainer`: URL 기반 문서 추출(Markdown) -> Edge TTS 내레이션 생성 -> AI 에이전트 기반 HTML/GSAP 씬 구성 -> HyperFrames MP4 렌더링 파이프라인 구축
- `exam-solver` 범용화: JSON/Markdown 문항 데이터로부터 HTML 타임라인을 자동 생성하는 템플릿/스크립트 분리
