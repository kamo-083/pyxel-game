import pyxel
from objects.player import Player

class GameScene:
    def __init__(self):
        self.scene = "game"        
        self.time = 0

        self.player = Player()

    def update(self):
        # プレイヤーの更新
        self.player.update()

        if pyxel.btnp(pyxel.KEY_SPACE):
            pyxel.play(3, 3)
        
        if pyxel.btnp(pyxel.KEY_RETURN):
            return "result"

    def draw(self):
        # 背景
        pyxel.bltm(0, 0, 0, 0, 0, 160, 120)   # タイルマップ全体を画面に表示する
        
        # プレイヤーの描画
        self.player.draw()

        ## キャラクター
        # プレイヤー
        frame = (pyxel.frame_count // 10) % 2   # 10フレームごとに画像を切り替える
        # 敵
        pyxel.blt(10, 50, 0, 3, 24 + frame * 8, 10, 8, 7)
        pyxel.blt(25, 50, 0, 19, 24 + frame * 8, 10, 8, 7)
        pyxel.blt(40, 50, 0, 32 + frame * 8, 26, 8, 11, 7)
        
        pyxel.text(4, 104, "D: move, Q: quit", 12)