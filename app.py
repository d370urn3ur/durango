import pyxel
from app_protocol import AppProtocol
from state.game_state import GameStateType
from state.state_intro import IntroState
from state.state_title import TitleState
from state.state_char_select import CharSelectState
from state.state_play import PlayState

class App(AppProtocol):

    def __init__(self):
        pyxel.init(128, 128, title='Durango', fps=60)
        pyxel.load('res.pyxres')

        self.states = {
            GameStateType.INTRO: IntroState(self),
            GameStateType.TITLE: TitleState(self),
            GameStateType.CHAR_SELECT: CharSelectState(self),
            GameStateType.PLAY: PlayState(self),
        }
        self.state = GameStateType.INTRO

        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()
        self.states[self.state].update()

    def draw(self):
        pyxel.cls(0)
        self.states[self.state].draw()

    def change_state(self, new_state: GameStateType):
        old_state = self.state
        self.state = new_state
        match new_state:
            case GameStateType.INTRO:
                pass