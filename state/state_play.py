from app_protocol import AppProtocol
from state.game_state import GameState

class PlayState(GameState):

    def __init__(self, app: AppProtocol):
        self.app = app

    def update(self):
        pass

    def draw(self):
        pass