# desktop-pests

Windows 바탕화면 위를 **작은 캐릭터들이 돌아다니게** 하는 장난감.
클릭하면 해당 캐릭터가 "잡혀서" 사라진다.

기본 캐릭터는 **페페(슬픈 개구리, 자체 벡터 드로잉)** 이며, 🧞 도라에몽, 🪳 바퀴벌레,
🤖 로봇, 👻 유령 등 여러 가지 중에서 선택하거나 **내가 가진 이미지 파일**을 직접
지정할 수도 있다.

## 특징

- **설치 없음**: Python 표준 라이브러리(`tkinter`) 만 사용 → Windows Python 설치 시 기본 포함
- **투명 배경**: Windows 의 `-transparentcolor` 속성으로 캐릭터만 보이게 처리
- **항상 위**: 다른 창 위를 돌아다님
- **랜덤 워크 + 경계 반사**
- **클릭 → 잡힘**: 짧게 깜빡인 뒤 사라짐. 모두 사라지면 자동 종료

## 빠른 시작 (Windows)

```cmd
REM 1) 이 폴더를 PC 로 복사한 뒤, cmd/PowerShell 에서:
cd desktop-pests
python -m src.main
```

또는 배치 파일:

```cmd
scripts\run.bat
```

## 사용법

```
python -m src.main [--pet NAME ...] [--count N] [--size PX] [--speed V] [--image PATH] [--list]
```

### 예시

```cmd
REM 페페 5마리 (기본, 최소 5)
python -m src.main

REM 도라에몽 5마리
python -m src.main --pet dorae --count 5

REM 바퀴벌레 7마리
python -m src.main --pet cockroach --count 7

REM 유령과 페페, 도라에몽 섞어서 9마리 (번갈아 배치)
python -m src.main --pet ghost --pet pepe --pet dorae --count 9

REM 사용 가능한 펫 목록 보기
python -m src.main --list

REM 내가 가진 이미지 파일로 띄우기 (PNG/GIF 기본 지원)
python -m src.main --image C:\Users\me\Pictures\myface.png --count 5

REM 크기·속도 조절
python -m src.main --pet robot --count 5 --size 128 --speed 4.0
```

### 기본값

| 옵션 | 기본 | 설명 |
|------|------|------|
| `--pet` | `pepe` | 여러 번 지정 시 무작위 배치. `--list` 로 전체 목록 확인. |
| `--count` | `5` | 몇 마리 띄울지. **최소 5 이상**. |
| `--size` | `96` | 한 마리 가로/세로 px. |
| `--speed` | `2.5` | 한 틱당 이동 픽셀. |
| `--image` | (없음) | PNG/GIF 파일 경로. 지정 시 `--pet` 보다 우선. JPG/WEBP 는 `pip install Pillow` 후 사용 가능. |

## 내장 펫 목록

### 벡터 자체 드로잉 (저작권 안전 버전)
- `dorae` — 파란 머리 + 흰 얼굴 + 수염
- `chunsik` — 노란 둥근 얼굴 + 작은 귀 + 분홍 볼
- `ponyo` — 빨간 머리 + 살색 얼굴 + 큰 눈
- `pepe` — 초록 얼굴 + 볼록 눈 + 내려간 입(슬픈 개구리 풍)

### 이모지 기반 (Segoe UI Emoji 컬러 렌더)
- `cockroach` 🪳
- `bug` 🪲
- `ghost` 👻
- `robot` 🤖
- `dino` 🦖
- `cat` 🐱
- `pig` 🐷
- `ufo` 🛸
- `alien` 👾
- `fire` 🔥

> 이모지는 Windows 의 **Segoe UI Emoji** 로 컬러 렌더링됩니다 (Windows 10 이상 기본 포함).

## 종료 방법

1. 모든 펫을 클릭해 잡으면 자동 종료
2. 또는 실행한 콘솔에서 `Ctrl+C`
3. 또는 작업 관리자에서 `python.exe` 종료

## 동작 원리 (간단)

- 펫 1마리 = 프레임리스 `Toplevel` 창 하나 (크기: `--size`)
- 창 배경은 자홍색(`#fe00fe`) 으로 채우고 `-transparentcolor` 로 완전 투명 처리
- 캔버스 위에 벡터(도라에몽) 또는 이모지 문자를 큰 폰트로 그림
- `after(30ms, tick)` 루프로 좌표를 갱신, 화면 경계에서 반사
- `<Button-1>` 바인딩 → 잡힘 애니메이션 후 `destroy`

## 플랫폼 주의사항

- **Windows**: 투명·항상 위·프레임리스 모두 정상 동작 ← 타겟 환경
- **macOS / Linux**: `-transparentcolor` 미지원. 배경이 자홍색 사각형으로 보임
  (포팅하려면 Qt 의 `WA_TranslucentBackground` 로 바꿔야 함)

## 단일 EXE 빌드 (배포용)

Python 설치 없이 **다른 사람도 .exe 하나만 받아 더블클릭**하면 실행되게 하려면
PyInstaller 로 단일 실행 파일을 만든다. Windows 에서 빌드해야 한다 (Linux 에선
Windows exe 를 만들 수 없다).

### 방법 1 — 로컬 Windows 에서 빌드 (간단)

```cmd
cd desktop-pests
scripts\build_win.bat
```

자동으로 PyInstaller 가 설치되고 `dist\desktop-pests.exe` 가 생성된다.
이 파일 하나만 다른 PC 에 복사해 더블클릭하면 바로 실행된다.
파일 크기는 약 15~30 MB (Python 런타임 번들 포함).

### 방법 2 — GitHub Actions 로 자동 빌드

`.github/workflows/build-windows.yml` 이 포함되어 있다. 이 repo 를 GitHub 에
올린 뒤:

- 태그 push (`git tag v0.1.0 && git push --tags`) → 자동 빌드 + Release 에 exe 첨부
- 또는 Actions 탭에서 **workflow_dispatch** 로 수동 실행 → artifact 다운로드

사내 동료에게는 Release 링크만 알려주면 끝.

### 배포 후 사용법 (Windows 사용자)

1. `desktop-pests.exe` 를 받아 아무 폴더에 둔다
2. 더블클릭 → 도라에몽 3마리가 바탕화면을 돌아다닌다
3. 다른 펫·마릿수로 실행하려면 **바로가기 파일**을 만든 뒤 속성 → 대상:
   ```
   C:\path\to\desktop-pests.exe --pet cockroach --count 5
   ```
4. 종료: 모든 펫을 클릭해 잡거나, 작업 관리자에서 `desktop-pests.exe` 종료

## 파일 구조

```
desktop-pests/
├── src/
│   ├── main.py               # argparse + mainloop
│   ├── pet.py                # Toplevel 기반 Pet 창 + 이동 로직
│   └── art.py                # 펫 드로잉 함수들
├── scripts/
│   ├── run.bat               # 개발자용 실행 래퍼
│   └── build_win.bat         # Windows 단일 exe 빌드 스크립트
├── .github/workflows/
│   └── build-windows.yml     # GitHub Actions 자동 빌드 워크플로우
├── run_app.py                # PyInstaller 엔트리 래퍼
├── requirements.txt
├── pyproject.toml
└── README.md
```
