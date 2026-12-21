import math

import assets


class Coin:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.taken = False

    def hit(self, cx, cy):
        return not self.taken and abs(self.x - cx) < 40 and abs(self.y - cy) < 40

    def draw(self, screen, cam, t):
        width = max(7, int(38 * abs(math.cos(t * 3 + self.x * 0.01))))       # دوران العملة
        pic = assets.scaled(assets.coinImg, width, 42)
        screen.blit(pic, pic.get_rect(center=(int(self.x - cam), int(self.y + math.sin(t * 4 + self.x) * 3))))
