import pyxel

class Enemy:
    def __init__(self, posX, posY):
        # 位置
        self.position_x = posX
        self.position_y = posY

        # 画像サイズ
        self.width = 10
        self.height = 8
        self.image_u = 19
        self.image_v = 24

        # 当たり判定
        self.collision_type = "circle"
        self.radius = self.height / 2

    def update(self):
        pass

    def draw(self):
        # アニメーション用のフレーム更新
        frame = (pyxel.frame_count // 10) % 2

        # 画像のずれを考慮した描画位置の計算
        posX = self.position_x - self.width / 2
        posY = self.position_y - self.height / 2
        
        pyxel.blt(posX, posY, 0,
                  self.image_u, self.image_v + frame * self.height, self.width, self.height, 7)

        # 当たり判定のデバッグ表示
        #pyxel.circb(self.position_x, self.position_y, self.radius, 8)