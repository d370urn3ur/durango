from typing import Protocol
from state.game_state import GameStateType

class AppProtocol(Protocol):

    def change_state(self, new_state: GameStateType): ...