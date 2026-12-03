from typing import Protocol
from enum import Enum, auto

class GameStateType(Enum):
    INTRO = auto()
    TITLE = auto()
    CHAR_SELECT = auto()
    PLAY = auto()

class GameState(Protocol):

    def update(self): ...
    def draw(self): ...