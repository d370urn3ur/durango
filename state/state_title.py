from state.game_state import GameState, GameStateType
from app_protocol import AppProtocol
import pyxel
from typing import Callable
from enum import Enum, auto

class TitleState(GameState):

    def __init__(self, app: AppProtocol):
        self.app = app
        self.show_selection = False
        self.selection = TitleOptions.START
        self.animator = TitleStateAnimator(
            duration = 3,
            on_finished = self._on_finish_animation
        )
        self.box = TitleBox(24, 48, 80, 40)

    def update(self):
        if not self.animator.finished:
            self.animator.update()
            return
        if pyxel.btnp(pyxel.KEY_DOWN) or pyxel.btnp(pyxel.KEY_UP):
            self._cycle_selection()
        if pyxel.btnp(pyxel.KEY_RETURN) or pyxel.btnp(pyxel.KEY_X) or pyxel.btnp(pyxel.KEY_Z):
            if self.selection == TitleOptions.START:
                self.app.change_state(GameStateType.PLAY)
                # self.app.change_state(GameStateType.CHAR_SELECT)
            
    def draw(self):
        pyxel.blt(
            0, self.animator.y,
            0, 0, 0,
            128, 16,
            0
        )
        if self.show_selection:
            self.box.draw()
            pyxel.text(52, 56, 'START', 7)
            pyxel.text(48, 72, 'OPTIONS', 7)
            self._draw_selection()

    def _on_finish_animation(self):
        self.show_selection = True

    def _cycle_selection(self):
        match self.selection:
            case TitleOptions.START:
                self.selection = TitleOptions.OPTIONS
            case TitleOptions.OPTIONS:
                self.selection = TitleOptions.START

    def _draw_selection(self):
        match self.selection:
            case TitleOptions.START:
                pyxel.blt(36, 56, 0, 0, 24, 8, 8, 0)
            case TitleOptions.OPTIONS:
                pyxel.blt(36, 72, 0, 0, 24, 8, 8, 0)

class TitleOptions(Enum):
    START = auto()
    OPTIONS = auto()

class TitleStateAnimator:

    def __init__(self, duration: float, on_finished: Callable):
        self.start, self.destination = 56, 16
        self.height = self.start - self.destination
        self.y = self.start
        self.duration = duration
        self.elapsed = 0
        self.on_finished = on_finished

    def update(self):
        self.elapsed += (1 / (self.duration * 60))
        increment = self.height * self.elapsed
        self.y = self.start - int(increment)
        if self.finished:
            self.y = self.destination
            self.on_finished()

    @property
    def finished(self) -> bool:
        return self.elapsed >= 1

class TitleBox:

    def __init__(self, x: int, y: int, w: int, h: int):
        self.x, self.y = x,y
        self.w, self.h = w,h

        tile_rows = (h // 8) - 2
        tile_cols = (w // 8) - 2
        
        right_x = self.x + w - 8
        bottom_y = self.y + h - 8

        self.box = [
            # --- 1. TOP ROW ---
            WindowCorner(self.x, self.y, 0),                                     # Top-Left
            *[WindowEdge(self.x + 8 + (c * 8), self.y, 0) for c in range(tile_cols)],  # Top Edges
            WindowCorner(right_x, self.y, 90),                                    # Top-Right

            # --- 2. MIDDLE SIDE EDGES ---
            # For each middle row, we generate both a Left Edge and a Right Edge
            *[WindowEdge(self.x, self.y + 8 + (r * 8), 270) for r in range(tile_rows)], # Left Edges
            *[WindowEdge(right_x, self.y + 8 + (r * 8), 90) for r in range(tile_rows)], # Right Edges

            # --- 3. BOTTOM ROW ---
            WindowCorner(self.x, bottom_y, 270),                                  # Bottom-Left
            *[WindowEdge(self.x + 8 + (c * 8), bottom_y, 180) for c in range(tile_cols)],# Bottom Edges
            WindowCorner(right_x, bottom_y, 180)                                   # Bottom-Right
        ]

    def update(self):
        pass

    def draw(self):
        for sprite in self.box:
            sprite.draw()

class WindowEdge:
    def __init__(self, x: int, y: int, rotation: int):
        self.x, self.y = x,y
        self.rotation = rotation

    def draw(self):
        pyxel.blt(
            self.x, self.y,
            0, 8, 16,
            8, 8, 0,
            self.rotation
        )

class WindowCorner:

    def __init__(self, x: int, y: int, rotation: int):
        self.x, self.y = x,y
        self.rotation = rotation

    def draw(self):
        pyxel.blt(
            self.x, self.y,
            0, 0, 16,
            8, 8, 0,
            self.rotation
        )