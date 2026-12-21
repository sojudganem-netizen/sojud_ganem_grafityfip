import pygame

import assets
import levels
from settings import *


class Level:
    # مستوى: العقبات والعملات + زمن المستوى
    def __init__(self, index):
        self.index = index
        self.name = levels.levelNames[index]
        self.speed = levels.levelSpeeds[index]
        self.length = levels.levelLengths[index]
        assets.loadTheme(levels.levelThemes[index])
        self.obstacles, self.coins = (levels.level1, levels.level2, levels.level3)[index]()
        self.time = 0

    def update(self, dt, wx):
        self.time += dt
        for o in self.obstacles:
            if abs(o.x - wx) < 1500:
                o.update(self.time)

    def hit(self, wx, y):
        # هل لمس اللاعب عقبة؟
        for o in self.obstacles:
            if o.x - 300 < wx < o.x + o.width + 300 and o.hit(wx, y, 21):
                return True
        return False

    def collect(self, wx, y):
        got = [c for c in self.coins if c.hit(wx, y)]
        for c in got:
            c.taken = True
        return got

    def draw(self, screen, cam):
        fx = self.length - cam                                  # خط النهاية
        if -50 < fx < W:
            for i, y in enumerate(range(CEIL, FLOOR, 20)):
                pygame.draw.rect(screen, WHITE if i % 2 else YELLOW, (fx, y, 20, 20))
                pygame.draw.rect(screen, YELLOW if i % 2 else WHITE, (fx + 20, y, 20, 20))
        for c in self.coins:
            if not c.taken and -40 < c.x - cam < W + 40:
                c.draw(screen, cam, self.time)
        for o in self.obstacles:
            if -260 < o.x - cam < W + 60:
                o.draw(screen, cam, self.time)
