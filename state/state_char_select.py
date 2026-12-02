from app_protocol import AppProtocol
import pyxel

class CharSelectState:

    def __init__(self, app: AppProtocol):
        self.app = app

    def update(self):
        pass

    def draw(self):
        pyxel.text(55, 55, 'CHAR SELECT', 7)