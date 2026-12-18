import pyxel

class Player:
    def __init__(self):
        # 位置
        self.position_x = 10
        self.position_y = 10

        # 画像サイズ、UV座標
        self.width = 8
        self.height = 11
        self.image_u = 0
        self.image_v = 11

        # 当たり判定用の半径
        self.radius = self.width / 2

    def update(self):
        if pyxel.btn(pyxel.KEY_D):
            self.position_x += 1
        if pyxel.btn(pyxel.KEY_A):
            self.position_x -= 1

    def draw(self):
        # アニメーション用のフレーム更新
        frame = (pyxel.frame_count // 10) % 2

        # 画像のずれを考慮した描画位置の計算
        posX = self.position_x - self.width / 2
        posY = self.position_y - self.height / 2
        
        pyxel.blt(posX, posY, 0,
                  self.image_u + frame * self.width, self.image_v, self.width, self.height, 7)

        # 当たり判定のデバッグ表示
        pyxel.circb(self.position_x, self.position_y, self.radius, 8)
