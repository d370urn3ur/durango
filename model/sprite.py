import pyxel
from typing import Optional

class Sprite:

    def __init__(self, x: int, y: int, img: int, u: int, v: int, w: int, h: int, trans: Optional[int] = None, rotation: int = 0):
        self.x, self.y = x,y
        self.img, self.u, self.v, self.w, self.h = img,u,v,w,h
        self.trans = trans
        self.rotation = rotation

    def update_pos(self, x: int, y: int):
        self.x += x
        self.y += y

    def draw(self):
        pyxel.blt(
            self.x, self.y,
            self.img, self.u, self.v,
            self.w, self.h,
            self.trans, self.rotation
        )