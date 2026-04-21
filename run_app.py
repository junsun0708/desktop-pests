"""PyInstaller 엔트리 포인트 (Windows .exe 빌드용).

`python -m src.main` 은 개발 시 실행하는 방식이고,
PyInstaller 는 단일 스크립트 파일을 엔트리로 받아야 해서 얇은 래퍼가 필요하다.
"""
from __future__ import annotations

import sys

from src.main import main


if __name__ == "__main__":
    sys.exit(main())
