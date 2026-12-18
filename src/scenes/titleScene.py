import pyxel

class TitleScene:
    def __init__(self):
        self.scene = "title"
        self.time = 0

    def update(self):
        if pyxel.btnp(pyxel.KEY_RETURN):
            return "game"

    def draw(self):
        pyxel.text(50, 50, "Game Title", 7)
        pyxel.text(50, 70, "Press Enter to Start", 7)