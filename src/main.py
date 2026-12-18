import pyxel
from scenes.titleScene import TitleScene
from scenes.gameScene import GameScene
from scenes.resultScene import ResultScene

class App:
    def __init__(self):
        pyxel.init(160, 120, title="Python Game")
        pyxel.load("../assets/game.pyxres")

        # シーンの初期化
        self.titleScene = TitleScene()
        self.gameScene = GameScene()
        self.resultScene = ResultScene()
        self.scene = "title"

        pyxel.playm(0, loop=True)
        pyxel.playm(1, loop=True)

        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()
            return

        next_scene = None

        # シーンごとの更新処理
        if self.scene == "title":
            next_scene = self.titleScene.update()
        elif self.scene == "game":
            next_scene = self.gameScene.update()
        elif self.scene == "result":
            next_scene = self.resultScene.update()

        # 遷移先が指定された場合だけ切り替える
        if next_scene is not None:
            self.scene = next_scene

    def draw(self):
        pyxel.cls(0)
        
        # シーンごとの描画処理
        if self.scene == "title":
            self.titleScene.draw()
        elif self.scene == "game":
            self.gameScene.draw()
        elif self.scene == "result":
            self.resultScene.draw()

App()
