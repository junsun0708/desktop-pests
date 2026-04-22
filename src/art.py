"""펫 종류별 드로잉 정의.

각 함수는 tkinter.Canvas 위에 캐릭터를 그린다.
캔버스 크기는 (size, size) 로 가정한다.
"""
from __future__ import annotations

import tkinter as tk
from typing import Callable

# ==== 이모지 기반 펫 ========================================================
# Windows 의 Segoe UI Emoji 로 컬러 렌더링된다.
EMOJI_PETS: dict[str, str] = {
    "cockroach": "🪳",
    "bug": "🪲",
    "ghost": "👻",
    "robot": "🤖",
    "dino": "🦖",
    "cat": "🐱",
    "pig": "🐷",
    "ufo": "🛸",
    "alien": "👾",
    "fire": "🔥",
}


def draw_emoji(canvas: tk.Canvas, size: int, emoji: str) -> None:
    """이모지 문자를 중앙에 큰 글씨로 그린다."""
    font_size = int(size * 0.7)
    canvas.create_text(
        size // 2,
        size // 2,
        text=emoji,
        font=("Segoe UI Emoji", font_size),
        anchor="center",
    )


# ==== 커스텀 벡터 펫: 도라에몽 스타일 ======================================
# 저작권 안전: 공식 이미지 불사용. 파란 머리 + 흰 얼굴 + 수염 등 공통 특징만 표현.
def draw_dorae(canvas: tk.Canvas, size: int) -> None:
    """Canvas 도형으로 도라에몽 풍 캐릭터를 그린다."""
    s = size
    # 바깥 머리 (파랑)
    canvas.create_oval(
        int(s * 0.05), int(s * 0.05),
        int(s * 0.95), int(s * 0.95),
        fill="#00a3e0", outline="#003a66", width=2,
    )
    # 얼굴 (흰색)
    canvas.create_oval(
        int(s * 0.18), int(s * 0.30),
        int(s * 0.82), int(s * 0.92),
        fill="#ffffff", outline="#003a66", width=1,
    )
    # 눈 두 개 (흰 배경)
    canvas.create_oval(
        int(s * 0.36), int(s * 0.26),
        int(s * 0.50), int(s * 0.46),
        fill="#ffffff", outline="#222", width=2,
    )
    canvas.create_oval(
        int(s * 0.50), int(s * 0.26),
        int(s * 0.64), int(s * 0.46),
        fill="#ffffff", outline="#222", width=2,
    )
    # 눈동자
    canvas.create_oval(
        int(s * 0.44), int(s * 0.35),
        int(s * 0.49), int(s * 0.44),
        fill="#222", outline="",
    )
    canvas.create_oval(
        int(s * 0.51), int(s * 0.35),
        int(s * 0.56), int(s * 0.44),
        fill="#222", outline="",
    )
    # 빨간 코
    canvas.create_oval(
        int(s * 0.46), int(s * 0.46),
        int(s * 0.54), int(s * 0.54),
        fill="#e53935", outline="#8b1e1a", width=1,
    )
    # 코-입 세로선
    canvas.create_line(
        s // 2, int(s * 0.54),
        s // 2, int(s * 0.72),
        fill="#222", width=2,
    )
    # 입
    canvas.create_arc(
        int(s * 0.32), int(s * 0.60),
        int(s * 0.68), int(s * 0.82),
        start=200, extent=140,
        style="arc", outline="#222", width=2,
    )
    # 수염 (좌/우 3개씩)
    whiskers = [
        # 왼쪽
        ((0.10, 0.55), (0.30, 0.50)),
        ((0.08, 0.62), (0.30, 0.60)),
        ((0.10, 0.70), (0.30, 0.68)),
        # 오른쪽
        ((0.70, 0.50), (0.90, 0.55)),
        ((0.70, 0.60), (0.92, 0.62)),
        ((0.70, 0.68), (0.90, 0.70)),
    ]
    for (x1, y1), (x2, y2) in whiskers:
        canvas.create_line(
            int(s * x1), int(s * y1),
            int(s * x2), int(s * y2),
            fill="#222", width=2,
        )
    # 빨간 목도리 (살짝)
    canvas.create_rectangle(
        int(s * 0.18), int(s * 0.86),
        int(s * 0.82), int(s * 0.98),
        fill="#e53935", outline="#8b1e1a", width=1,
    )


# ==== 커스텀 벡터 펫: 춘식이 풍 ============================================
# 저작권 안전: 공식 이미지 불사용. 노란 원형 얼굴 + 작은 귀 + 분홍 볼 등 일반 특징만.
def draw_chunsik(canvas: tk.Canvas, size: int) -> None:
    s = size
    # 얼굴 (노랑)
    canvas.create_oval(
        int(s * 0.10), int(s * 0.18),
        int(s * 0.90), int(s * 0.92),
        fill="#f4c430", outline="#8a6d19", width=2,
    )
    # 양쪽 작은 귀 (삼각)
    canvas.create_polygon(
        int(s * 0.20), int(s * 0.28),
        int(s * 0.28), int(s * 0.10),
        int(s * 0.36), int(s * 0.28),
        fill="#f4c430", outline="#8a6d19", width=2,
    )
    canvas.create_polygon(
        int(s * 0.64), int(s * 0.28),
        int(s * 0.72), int(s * 0.10),
        int(s * 0.80), int(s * 0.28),
        fill="#f4c430", outline="#8a6d19", width=2,
    )
    # 분홍 볼 (양쪽)
    canvas.create_oval(
        int(s * 0.15), int(s * 0.55),
        int(s * 0.30), int(s * 0.67),
        fill="#ffb3c6", outline="",
    )
    canvas.create_oval(
        int(s * 0.70), int(s * 0.55),
        int(s * 0.85), int(s * 0.67),
        fill="#ffb3c6", outline="",
    )
    # 큰 눈 두 개 (까만 점)
    canvas.create_oval(
        int(s * 0.34), int(s * 0.42),
        int(s * 0.44), int(s * 0.54),
        fill="#222", outline="",
    )
    canvas.create_oval(
        int(s * 0.56), int(s * 0.42),
        int(s * 0.66), int(s * 0.54),
        fill="#222", outline="",
    )
    # 작은 눈 하이라이트
    canvas.create_oval(
        int(s * 0.37), int(s * 0.44),
        int(s * 0.40), int(s * 0.47),
        fill="#ffffff", outline="",
    )
    canvas.create_oval(
        int(s * 0.59), int(s * 0.44),
        int(s * 0.62), int(s * 0.47),
        fill="#ffffff", outline="",
    )
    # 입 (작은 w 모양)
    canvas.create_line(
        int(s * 0.44), int(s * 0.66),
        int(s * 0.50), int(s * 0.72),
        int(s * 0.56), int(s * 0.66),
        fill="#3b2a12", width=2, smooth=True,
    )


# ==== 커스텀 벡터 펫: 포뇨 풍 (빨간 머리 작은 캐릭터) =======================
# 저작권 안전: 공식 이미지 불사용. 빨간 머리 + 둥근 얼굴 + 큰 눈의 일반 표현.
def draw_ponyo(canvas: tk.Canvas, size: int) -> None:
    s = size
    # 빨간 머리카락 (뒤쪽 큰 덩어리)
    canvas.create_oval(
        int(s * 0.08), int(s * 0.05),
        int(s * 0.92), int(s * 0.80),
        fill="#d32f2f", outline="#7a1a1a", width=2,
    )
    # 얼굴 (살색 원)
    canvas.create_oval(
        int(s * 0.22), int(s * 0.30),
        int(s * 0.78), int(s * 0.85),
        fill="#ffe0b2", outline="#a26b2e", width=2,
    )
    # 머리 위 작은 삐침 두 개 (앞머리 가르마 느낌)
    canvas.create_polygon(
        int(s * 0.38), int(s * 0.30),
        int(s * 0.45), int(s * 0.18),
        int(s * 0.48), int(s * 0.30),
        fill="#d32f2f", outline="#7a1a1a", width=1,
    )
    canvas.create_polygon(
        int(s * 0.52), int(s * 0.30),
        int(s * 0.55), int(s * 0.18),
        int(s * 0.62), int(s * 0.30),
        fill="#d32f2f", outline="#7a1a1a", width=1,
    )
    # 큰 눈 두 개 (흰 배경)
    canvas.create_oval(
        int(s * 0.30), int(s * 0.44),
        int(s * 0.46), int(s * 0.60),
        fill="#ffffff", outline="#222", width=2,
    )
    canvas.create_oval(
        int(s * 0.54), int(s * 0.44),
        int(s * 0.70), int(s * 0.60),
        fill="#ffffff", outline="#222", width=2,
    )
    # 눈동자 (큰 검은 원)
    canvas.create_oval(
        int(s * 0.34), int(s * 0.47),
        int(s * 0.42), int(s * 0.57),
        fill="#222", outline="",
    )
    canvas.create_oval(
        int(s * 0.58), int(s * 0.47),
        int(s * 0.66), int(s * 0.57),
        fill="#222", outline="",
    )
    # 눈 하이라이트
    canvas.create_oval(
        int(s * 0.36), int(s * 0.48),
        int(s * 0.39), int(s * 0.51),
        fill="#ffffff", outline="",
    )
    canvas.create_oval(
        int(s * 0.60), int(s * 0.48),
        int(s * 0.63), int(s * 0.51),
        fill="#ffffff", outline="",
    )
    # 작은 미소
    canvas.create_arc(
        int(s * 0.42), int(s * 0.62),
        int(s * 0.58), int(s * 0.76),
        start=200, extent=140,
        style="arc", outline="#7a1a1a", width=2,
    )
    # 양쪽 볼터치
    canvas.create_oval(
        int(s * 0.24), int(s * 0.62),
        int(s * 0.32), int(s * 0.70),
        fill="#ff8a80", outline="",
    )
    canvas.create_oval(
        int(s * 0.68), int(s * 0.62),
        int(s * 0.76), int(s * 0.70),
        fill="#ff8a80", outline="",
    )


# ==== 커스텀 벡터 펫: 페페(슬픈 개구리) 풍 ==================================
# 저작권 안전: 공식 이미지 불사용. 초록 얼굴 + 볼록 눈 + 내려간 입 등 일반 특징만.
def draw_pepe(canvas: tk.Canvas, size: int) -> None:
    s = size
    # 얼굴 (연한 초록 바탕)
    canvas.create_oval(
        int(s * 0.08), int(s * 0.22),
        int(s * 0.92), int(s * 0.95),
        fill="#7fbf4e", outline="#3a5d22", width=2,
    )
    # 턱 하이라이트 (살짝 밝은 영역)
    canvas.create_oval(
        int(s * 0.22), int(s * 0.58),
        int(s * 0.78), int(s * 0.90),
        fill="#a3d46e", outline="",
    )
    # 양쪽 눈두덩 (동그랗게 튀어나온 초록 혹)
    canvas.create_oval(
        int(s * 0.12), int(s * 0.08),
        int(s * 0.46), int(s * 0.42),
        fill="#7fbf4e", outline="#3a5d22", width=2,
    )
    canvas.create_oval(
        int(s * 0.54), int(s * 0.08),
        int(s * 0.88), int(s * 0.42),
        fill="#7fbf4e", outline="#3a5d22", width=2,
    )
    # 눈 흰자
    canvas.create_oval(
        int(s * 0.17), int(s * 0.14),
        int(s * 0.41), int(s * 0.38),
        fill="#ffffff", outline="#222", width=2,
    )
    canvas.create_oval(
        int(s * 0.59), int(s * 0.14),
        int(s * 0.83), int(s * 0.38),
        fill="#ffffff", outline="#222", width=2,
    )
    # 눈동자 (살짝 안쪽으로 몰린 슬픈 눈)
    canvas.create_oval(
        int(s * 0.28), int(s * 0.22),
        int(s * 0.36), int(s * 0.32),
        fill="#222", outline="",
    )
    canvas.create_oval(
        int(s * 0.64), int(s * 0.22),
        int(s * 0.72), int(s * 0.32),
        fill="#222", outline="",
    )
    # 눈 하이라이트
    canvas.create_oval(
        int(s * 0.30), int(s * 0.24),
        int(s * 0.33), int(s * 0.27),
        fill="#ffffff", outline="",
    )
    canvas.create_oval(
        int(s * 0.66), int(s * 0.24),
        int(s * 0.69), int(s * 0.27),
        fill="#ffffff", outline="",
    )
    # 양쪽 눈꺼풀 (슬픈 팔자 느낌, 위에서 살짝 덮이게)
    canvas.create_arc(
        int(s * 0.17), int(s * 0.12),
        int(s * 0.41), int(s * 0.36),
        start=20, extent=140,
        style="chord", fill="#7fbf4e", outline="#3a5d22", width=2,
    )
    canvas.create_arc(
        int(s * 0.59), int(s * 0.12),
        int(s * 0.83), int(s * 0.36),
        start=20, extent=140,
        style="chord", fill="#7fbf4e", outline="#3a5d22", width=2,
    )
    # 콧구멍 두 개
    canvas.create_oval(
        int(s * 0.44), int(s * 0.50),
        int(s * 0.48), int(s * 0.54),
        fill="#3a5d22", outline="",
    )
    canvas.create_oval(
        int(s * 0.52), int(s * 0.50),
        int(s * 0.56), int(s * 0.54),
        fill="#3a5d22", outline="",
    )
    # 입술 (양끝이 내려간 넓은 입 — 슬픈 표정)
    canvas.create_line(
        int(s * 0.18), int(s * 0.72),
        int(s * 0.30), int(s * 0.76),
        int(s * 0.50), int(s * 0.78),
        int(s * 0.70), int(s * 0.76),
        int(s * 0.82), int(s * 0.72),
        fill="#2d2416", width=3, smooth=True,
    )
    # 입 가운데 살짝 처진 아래쪽 선
    canvas.create_line(
        int(s * 0.40), int(s * 0.80),
        int(s * 0.50), int(s * 0.83),
        int(s * 0.60), int(s * 0.80),
        fill="#2d2416", width=2, smooth=True,
    )


# ==== 커스텀 이미지 ==========================================================
def draw_custom_image(canvas: tk.Canvas, size: int, image_path: str) -> tk.PhotoImage:
    """사용자가 지정한 이미지 파일을 Canvas 중앙에 그린다.

    반환된 PhotoImage 는 GC 방지를 위해 호출부에서 참조 유지해야 한다.
    PNG/GIF 는 표준 tkinter 로 바로 지원. JPG/WEBP 는 Pillow 필요.
    """
    photo: tk.PhotoImage
    try:
        photo = tk.PhotoImage(file=image_path)
    except tk.TclError:
        # 표준 tk 에서 못 읽으면 Pillow 로 폴백
        from PIL import Image, ImageTk  # type: ignore[import-not-found]
        img = Image.open(image_path).convert("RGBA")
        img.thumbnail((size, size))
        photo = ImageTk.PhotoImage(img)
    canvas.create_image(size // 2, size // 2, image=photo, anchor="center")
    return photo


# ==== 펫 등록 테이블 =========================================================
# name → 드로잉 함수. draw_emoji 는 clousure 로 래핑.
def _emoji_drawer(emoji: str) -> Callable[[tk.Canvas, int], None]:
    def _draw(canvas: tk.Canvas, size: int) -> None:
        draw_emoji(canvas, size, emoji)
    return _draw


PET_DRAWERS: dict[str, Callable[[tk.Canvas, int], None]] = {
    "dorae": draw_dorae,
    "chunsik": draw_chunsik,
    "ponyo": draw_ponyo,
    "pepe": draw_pepe,
    **{name: _emoji_drawer(emoji) for name, emoji in EMOJI_PETS.items()},
}


PET_CHOICES: tuple[str, ...] = tuple(PET_DRAWERS.keys())
