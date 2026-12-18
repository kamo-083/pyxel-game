import math
import pyxel

class Flipper:
    def __init__(self):
        # 支点の位置
        self.position_x = 120
        self.position_y = 110

        # 長さ
        self.length = 40
        # 現在の角度(ラジアン)
        self.angle = 0.0
        # 目標角度
        self.target_angle = 0.0
        # 回転速度
        self.rotation_speed = 0.35

        # カプセル形状の当たり判定用の半径
        self.radius = 2
        self.collision_type = "capsule"

    def get_segment(self):
        """フリッパーの軸から先端までの線分を返す。"""
        start = (self.position_x, self.position_y)
        end = (
            self.position_x + math.cos(self.angle) * self.length,
            self.position_y + math.sin(self.angle) * self.length,
        )
        return start, end
    
    def update(self):
        # 目標角度を決定する
        if pyxel.btn(pyxel.KEY_SPACE):
            self.target_angle = -math.radians(55)
        else:
            self.target_angle = 0.0

        # 現在の角度を目標角度に近づける
        self.angle += (self.target_angle - self.angle) * self.rotation_speed

    def draw(self):
        # 軸は常に固定位置に置く (多重代入)
        (pivot_x, pivot_y), (tip_x, tip_y) = self.get_segment()

        # フリッパーの支点とアームを描画する
        pyxel.circ(pivot_x, pivot_y, 3, 10)
        pyxel.line(pivot_x, pivot_y, tip_x, tip_y, 9)
        pyxel.circ(tip_x, tip_y, 2, 9)

        pyxel.text(4, 95, f"flipper p:{pivot_x:.2f},{pivot_y:.2f}, t:{tip_x:.2f},{tip_y:.2f}", 8)
