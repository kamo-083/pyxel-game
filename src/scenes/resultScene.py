import pyxel

class ResultScene:
    def __init__(self):
        self.scene = "result"
        self.time = 0

    def update(self):
        if pyxel.btnp(pyxel.KEY_RETURN):
            return "title"

    def draw(self):
        pyxel.text(50, 50, "Result", 7)
        pyxel.text(50, 70, "Press Enter to Title", 7)