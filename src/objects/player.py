import pyxel
from systems.collision import closest_point_on_segment

class Player:
    def __init__(self):
        # 位置
        self.position_x = 10
        self.position_y = 10

        # 速度
        self.velocity_x = 0
        self.velocity_y = 0

        # 跳ね返りの倍率
        self.bounce_factor_enemy = 1.2
        self.bounce_factor_object = 0.9

        # 画像サイズ、UV座標
        self.width = 8
        self.height = 11
        self.image_u = 0
        self.image_v = 11

        # 当たり判定
        self.collision_type = "circle"
        self.radius = self.width / 2

    def update(self):
        # 入力から速度を決める
        #self.velocity_x = 0
        #if pyxel.btn(pyxel.KEY_D):
        #    self.velocity_x += 1
        #if pyxel.btn(pyxel.KEY_A):
        #    self.velocity_x -= 1

        # 重力を反映
        self.velocity_y += 0.2

        # 速度を位置に反映する
        self.position_x += self.velocity_x
        self.position_y += self.velocity_y

    def draw(self):
        # アニメーション用のフレーム更新
        frame = (pyxel.frame_count // 10) % 2

        # 画像のずれを考慮した描画位置の計算
        posX = self.position_x - self.width / 2
        posY = self.position_y - self.height / 2
        
        pyxel.blt(posX, posY, 0,
                  self.image_u + frame * self.width, self.image_v, self.width, self.height, 7)

        # 当たり判定のデバッグ表示
        #pyxel.circb(self.position_x, self.position_y, self.radius, 8)

    def hit_enemy(self, enemy):
        # 敵からプレイヤーへ向かう方向を求める
        dx = self.position_x - enemy.position_x
        dy = self.position_y - enemy.position_y
        distance = (dx * dx + dy * dy) ** 0.5

        # 中心が完全に重なった場合は、現在の移動方向を反発方向にする
        if distance == 0:
            dx = -self.velocity_x
            dy = -self.velocity_y
            distance = (dx * dx + dy * dy) ** 0.5

        if distance == 0:
            dx, dy, distance = 1, 0, 1

        normal_x = dx / distance
        normal_y = dy / distance

        # めり込みを解消して、次のフレームに再び重ならないようにする
        overlap = self.radius + enemy.radius - distance
        if overlap > 0:
            self.position_x += normal_x * (overlap + 0.01)
            self.position_y += normal_y * (overlap + 0.01)

        # 衝突面へ向かっている速度だけを反射する
        velocity_into_surface = (
            self.velocity_x * normal_x + self.velocity_y * normal_y
        )
        factor = 1 + self.bounce_factor_enemy
        if velocity_into_surface < 0:
            self.velocity_x -= factor * velocity_into_surface * normal_x
            self.velocity_y -= factor * velocity_into_surface * normal_y

    def hit_flipper(self, flipper):
        # フリッパーの線分を取得
        start, end = flipper.get_segment()

        # プレイヤーの中心からフリッパーの線分上の最近接点を求める
        closest_x, closest_y = closest_point_on_segment(
            self.position_x,
            self.position_y,
            start,
            end,
        )

        # 最近接点とプレイヤーの中心との距離を計算
        dx = self.position_x - closest_x
        dy = self.position_y - closest_y
        distance_squared = dx * dx + dy * dy
        radius_sum = self.radius + flipper.radius

        # 衝突している場合は反発処理を行う
        if distance_squared <= radius_sum * radius_sum:
            distance = distance_squared ** 0.5

            # 中心が完全に重なった場合は、現在の移動方向を反発方向にする
            if distance == 0:
                dx = -self.velocity_x
                dy = -self.velocity_y
                distance = (dx * dx + dy * dy) ** 0.5

            if distance == 0:
                dx, dy, distance = 1, 0, 1

            normal_x = dx / distance
            normal_y = dy / distance

            # めり込みを解消して、次のフレームに再び重ならないようにする
            overlap = radius_sum - distance
            if overlap > 0:
                self.position_x += normal_x * (overlap + 0.01)
                self.position_y += normal_y * (overlap + 0.01)

            # 衝突面へ向かっている速度だけを反射する
            velocity_into_surface = (
                self.velocity_x * normal_x + self.velocity_y * normal_y
        )   
            factor = 1 + self.bounce_factor_object
            if velocity_into_surface < 0:
                self.velocity_x -= factor * velocity_into_surface * normal_x
                self.velocity_y -= factor * velocity_into_surface * normal_y