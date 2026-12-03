from model.sprite import Sprite

class Player(Sprite):

    def __init__(self, x: int, y: int):
        super().__init__(x, y, 0, 8, 24, 8, 8, 0)