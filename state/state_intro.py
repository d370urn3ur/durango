from state.game_state import GameState, GameStateType
from app_protocol import AppProtocol
from typing import Callable
import pyxel

class IntroState(GameState):

    def __init__(self, app: AppProtocol):
        self.app = app
        self.animator = IntroAnimator(
            duration = 3, 
            on_finished = lambda: self.app.change_state(GameStateType.TITLE)
        )

    def update(self):
        if not self.animator.finished:
            self.animator.update()

    def draw(self):
        pyxel.dither(self.animator.elapsed)
        pyxel.blt(
            0, 56,
            0, 0, 0,
            128, 16,
            0
        )

class IntroAnimator:

    def __init__(self, duration: float, on_finished: Callable):
        self.duration = duration
        self.elapsed = 0
        self.on_finished = on_finished

    def update(self):
        self.elapsed += (1 / (self.duration * 60))
        if self.finished:
            self.on_finished()

    @property
    def finished(self) -> bool:
        return self.elapsed >= 1