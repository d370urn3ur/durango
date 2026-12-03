import pyxel
from app_protocol import AppProtocol
from state.game_state import GameState
from model.player import Player

class PlayState(GameState):

    def __init__(self, app: AppProtocol):
        self.app = app
        self.player = Player(20, 20)

    def update(self):
        step = [0,0]
        rotate = False
        if pyxel.btn(pyxel.KEY_UP):
            step[1] = -1
            rotate = True
        if pyxel.btn(pyxel.KEY_RIGHT):
            step[0] = 1
            rotate = True
        if pyxel.btn(pyxel.KEY_DOWN):
            step[1] = 1
            rotate = True
        if pyxel.btn(pyxel.KEY_LEFT):
            step[0] = -1
            rotate = True

        self.player.update_pos(step[0], step[1])
        if rotate:
            self.player.rotation = int(pyxel.atan2(step[1], step[0])) + 90

    def draw(self):
        self.player.draw()