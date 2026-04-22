"""desktop-pests 엔트리포인트.

사용 예:
    python -m src.main                       # 기본: 페페 5마리
    python -m src.main --pet cockroach --count 6
    python -m src.main --pet dorae --pet ghost --count 8
    python -m src.main --image C:\\path\\to\\my.png --count 5
    python -m src.main --list                # 사용 가능한 펫 목록

마우스로 클릭하면 해당 펫이 "잡혀서" 사라진다.
전체 종료: 콘솔에서 Ctrl+C.
"""
from __future__ import annotations

import argparse
import random
import sys
import tkinter as tk
from pathlib import Path

from src.art import PET_CHOICES
from src.pet import Pet

DEFAULT_PET = "pepe"
DEFAULT_COUNT = 5
MIN_COUNT = 5
TICK_MS = 30  # 약 33 fps


def _parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="desktop-pests",
        description="윈도우 바탕화면 위에 작은 캐릭터들을 띄워 놀게 합니다.",
    )
    parser.add_argument(
        "--pet",
        action="append",
        choices=list(PET_CHOICES),
        help=f"띄울 펫 종류. 여러 번 지정하면 무작위로 섞어 띄움. 기본={DEFAULT_PET}",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=DEFAULT_COUNT,
        help=f"총 몇 마리 띄울지 (기본={DEFAULT_COUNT}, 최소={MIN_COUNT}). "
             "--image 와 함께면 이미지 펫 마릿수.",
    )
    parser.add_argument(
        "--size",
        type=int,
        default=96,
        help="펫 한 마리의 가로/세로 크기 px (기본=96).",
    )
    parser.add_argument(
        "--speed",
        type=float,
        default=2.5,
        help="이동 속도 (픽셀/틱) (기본=2.5).",
    )
    parser.add_argument(
        "--image",
        type=Path,
        help="PNG/GIF(또는 Pillow 있으면 JPG/WEBP 등) 커스텀 이미지 경로. "
             "지정 시 --pet 보다 우선하며 그 이미지가 --count 마리 띄움.",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="사용 가능한 펫 이름을 출력하고 종료.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv if argv is not None else sys.argv[1:])

    if args.list:
        print("사용 가능한 펫:")
        for name in PET_CHOICES:
            print(f"  - {name}")
        print("\n커스텀 이미지도 쓸 수 있습니다: --image C:\\path\\to\\image.png")
        return 0

    if args.count < MIN_COUNT:
        print(f"--count 는 {MIN_COUNT} 이상이어야 합니다.", file=sys.stderr)
        return 2

    if args.image is not None and not args.image.is_file():
        print(f"이미지 파일을 찾을 수 없습니다: {args.image}", file=sys.stderr)
        return 2

    pet_names: list[str] = []
    if args.image is None:
        chosen = args.pet or [DEFAULT_PET]
        # --count 만큼 채워서 순환 배치.
        for i in range(args.count):
            pet_names.append(chosen[i % len(chosen)])

    root = tk.Tk()
    root.withdraw()  # 루트 창은 숨김. Toplevel 만 화면에.

    pets: list[Pet] = []
    for i in range(args.count):
        pet = Pet(
            root,
            pet_name=pet_names[i] if args.image is None else "__custom__",
            size=args.size,
            speed=args.speed,
            custom_image=str(args.image) if args.image else None,
        )
        pets.append(pet)

    def tick() -> None:
        alive = [p for p in pets if p.alive]
        for p in alive:
            p.tick()
        # 모두 잡혀서 사라지면 종료.
        if not alive:
            root.after(500, root.destroy)
            return
        root.after(TICK_MS, tick)

    root.after(TICK_MS, tick)

    # 콘솔 Ctrl+C 로 종료 가능하도록 시그널 수신 지원.
    try:
        root.mainloop()
    except KeyboardInterrupt:
        for p in pets:
            p.destroy()
        try:
            root.destroy()
        except tk.TclError:
            pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
