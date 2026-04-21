"""데스크톱을 떠도는 펫 창 하나.

각 Pet 인스턴스는 Toplevel 창 하나이고 다음 속성을 가진다:
- 프레임리스 (제목줄·테두리 제거)
- 항상 위 (topmost)
- 투명 배경 (Windows: attributes('-transparentcolor'))
- 랜덤 워크 이동 (주기적으로 방향 변경)
- 클릭 시 "잡힘" 애니메이션 후 destroy
"""
from __future__ import annotations

import math
import random
import tkinter as tk
from typing import Callable

from src.art import PET_DRAWERS, draw_custom_image

# 투명 처리될 배경 색 (거의 쓰이지 않는 자홍색 계열로 지정).
# Windows 의 '-transparentcolor' 는 정확히 일치하는 픽셀만 투명화한다.
TRANSPARENT_COLOR = "#fe00fe"


class Pet:
    def __init__(
        self,
        root: tk.Tk,
        *,
        pet_name: str,
        size: int = 96,
        speed: float = 2.5,
        screen_bounds: tuple[int, int] | None = None,
        custom_image: str | None = None,
        on_caught: Callable[["Pet"], None] | None = None,
    ) -> None:
        self._root = root
        self._pet_name = pet_name
        self._size = size
        self._speed = speed
        self._custom_image = custom_image
        self._on_caught = on_caught
        self._alive = True

        self._win = tk.Toplevel(root)
        self._win.overrideredirect(True)        # 제목줄/테두리 제거
        self._win.attributes("-topmost", True)  # 항상 위
        try:
            # Windows 전용: 특정 색을 완전 투명으로 처리.
            self._win.attributes("-transparentcolor", TRANSPARENT_COLOR)
        except tk.TclError:
            # macOS/Linux 는 이 속성을 지원하지 않음. 배경색이 그대로 보임.
            pass

        # 화면 경계.
        if screen_bounds is None:
            self._sw = root.winfo_screenwidth()
            self._sh = root.winfo_screenheight()
        else:
            self._sw, self._sh = screen_bounds

        # 캔버스.
        self._canvas = tk.Canvas(
            self._win,
            width=size,
            height=size,
            bg=TRANSPARENT_COLOR,
            highlightthickness=0,
            bd=0,
        )
        self._canvas.pack()

        self._draw()

        # 초기 위치 & 속도.
        self._x = random.randint(0, max(0, self._sw - size))
        self._y = random.randint(0, max(0, self._sh - size))
        angle = random.uniform(0, 2 * math.pi)
        self._vx = math.cos(angle) * speed
        self._vy = math.sin(angle) * speed

        self._apply_geometry()

        # 이벤트 바인딩.
        self._win.bind("<Button-1>", self._on_click)

    # ---- 내부 드로잉 --------------------------------------------------------

    def _draw(self) -> None:
        """펫 그림을 캔버스에 그린다. custom_image 지정 시 그걸 우선."""
        if self._custom_image:
            # PhotoImage 는 GC 되지 않도록 인스턴스 속성으로 보관한다.
            self._photo = draw_custom_image(self._canvas, self._size, self._custom_image)
            return
        drawer = PET_DRAWERS.get(self._pet_name)
        if drawer is None:
            raise ValueError(f"알 수 없는 펫: {self._pet_name}")
        drawer(self._canvas, self._size)

    def _apply_geometry(self) -> None:
        self._win.geometry(
            f"{self._size}x{self._size}+{int(self._x)}+{int(self._y)}"
        )

    # ---- 이동 로직 ----------------------------------------------------------

    def tick(self) -> None:
        """한 프레임 진행. 랜덤 워크 방향 섭동 + 화면 경계 반사."""
        if not self._alive:
            return

        # 살짝 방향 바꿈.
        if random.random() < 0.04:
            delta = random.uniform(-0.6, 0.6)
            cos_d, sin_d = math.cos(delta), math.sin(delta)
            vx, vy = self._vx, self._vy
            self._vx = vx * cos_d - vy * sin_d
            self._vy = vx * sin_d + vy * cos_d

        self._x += self._vx
        self._y += self._vy

        # 경계 반사.
        if self._x < 0:
            self._x = 0
            self._vx = abs(self._vx)
        elif self._x > self._sw - self._size:
            self._x = self._sw - self._size
            self._vx = -abs(self._vx)
        if self._y < 0:
            self._y = 0
            self._vy = abs(self._vy)
        elif self._y > self._sh - self._size:
            self._y = self._sh - self._size
            self._vy = -abs(self._vy)

        self._apply_geometry()

    # ---- 이벤트 -------------------------------------------------------------

    def _on_click(self, _event: tk.Event) -> None:
        """클릭되면 짧게 깜빡이다 사라진다."""
        if not self._alive:
            return
        self._alive = False
        self._flash_and_destroy(blinks=4)

    def _flash_and_destroy(self, blinks: int) -> None:
        if blinks <= 0:
            self.destroy()
            return
        visible = (blinks % 2 == 0)
        try:
            self._win.attributes("-alpha", 0.2 if not visible else 1.0)
        except tk.TclError:
            pass
        self._root.after(60, lambda: self._flash_and_destroy(blinks - 1))

    # ---- 수명 관리 ----------------------------------------------------------

    @property
    def alive(self) -> bool:
        return self._alive

    def destroy(self) -> None:
        self._alive = False
        try:
            self._win.destroy()
        except tk.TclError:
            pass
        if self._on_caught is not None:
            self._on_caught(self)
