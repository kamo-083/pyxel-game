import pyxel
from objects.player import Player
from objects.enemy import Enemy
from objects.flipper import Flipper
from systems.collisionManager import CollisionManager

class GameScene:
    def __init__(self):
        self.scene = "game"        
        self.time = 0

        # プレイヤーの初期化
        self.player = Player()
        # 敵の初期化
        self.enemy = Enemy(9, 30)
        self.enemy2 = Enemy(40, 60)
        self.enemy3 = Enemy(15, 100)
        # フリッパーの初期化
        self.flipper = Flipper()

        # 衝突判定マネージャーの初期化
        self.collisionManager = CollisionManager()
        self.collisionManager.register(self.enemy)
        self.collisionManager.register(self.enemy2)
        self.collisionManager.register(self.enemy3)
        self.collisionManager.register(self.flipper)
        
        self.hit_player = False

    def update(self):
        # フリッパーの更新
        self.flipper.update()
        # プレイヤーの更新
        self.player.update()
        # 敵の更新
        self.enemy.update()
        self.enemy2.update()
        self.enemy3.update()

        # 衝突判定のチェック
        self.hit_player = False
        hits = self.collisionManager.check_player(self.player)
        for obj in hits:
                # 衝突時の処理
                self.hit_player = True
                if obj.collision_type == "circle":
                    self.player.hit_enemy(obj)
                else:
                    self.player.hit_flipper(obj)

        if pyxel.btnp(pyxel.KEY_SPACE):
            pyxel.play(3, 3)        
        if pyxel.btnp(pyxel.KEY_RETURN):
            return "result"

    def draw(self):
        # 背景
        pyxel.bltm(0, 0, 0, 0, 0, 160, 120)   # タイルマップ全体を画面に表示する
        
        # フリッパーの描画
        self.flipper.draw()
        # 敵の描画
        self.enemy.draw()
        self.enemy2.draw()
        self.enemy3.draw()
        # プレイヤーの描画
        self.player.draw()

        ## キャラクター
        #frame = (pyxel.frame_count // 10) % 2   # 10フレームごとに画像を切り替える        
        #pyxel.blt(10, 50, 0, 3, 24 + frame * 8, 10, 8, 7)
        #pyxel.blt(25, 50, 0, 19, 24 + frame * 8, 10, 8, 7)
        #pyxel.blt(40, 50, 0, 32 + frame * 8, 26, 8, 11, 7)
        
        pyxel.text(4, 104, f"hit enemy: {self.hit_player}", 8)
