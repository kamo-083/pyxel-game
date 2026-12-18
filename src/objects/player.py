import pyxel

class Player:
    def __init__(self):
        self.position_x = 10
        self.position_y = 10

    def update(self):
        if pyxel.btn(pyxel.KEY_D):
            self.position_x += 1
        if pyxel.btn(pyxel.KEY_A):
            self.position_x -= 1

    def draw(self):
        frame = (pyxel.frame_count // 10) % 2   # 10フレームごとに画像を切り替える
        pyxel.blt(self.position_x, self.position_y, 0, frame * 8, 11, 8, 11, 7)
