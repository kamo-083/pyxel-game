from systems.collision import check_circle

class CollisionManager:
    def __init__(self):
        self.objects = []

    # 判定対象の登録
    def register(self, obj):
        self.objects.append(obj)

    # 判定対象の登録解除
    def unregister(self, obj):
        if obj in self.objects:
            self.objects.remove(obj)

    # 登録情報の初期化
    def clear(self):
        self.objects.clear()

    # プレイヤーとの当たり判定
    def check_player(self, player):
        hits = []

        for obj in self.objects:
            if obj is player:
                continue

            if check_circle(player, obj):
                hits.append(obj)

        return hits