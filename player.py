import math
import pygame

import assets
from settings import *
from utils import clamp


class Player:
    def __init__(self):
        self.top = CEIL + 28
        self.bottom = FLOOR - 28
        self.t = 0
        self.reset()

    def reset(self):
        self.y = float(self.bottom)
        self.vy = 0.0
        self.gravity = 1           # 1 = ينزل تحت ، -1 = يطلع فوق
        self.angle = 0

    def flip(self):
        self.gravity = -self.gravity
        if self.top + 0.5 < self.y < self.bottom - 0.5:      # لو في الهواء نبطّئ السرعة
            self.vy *= 0.4

    def spin(self, dt):
        self.t += dt
        self.angle = (self.angle + 110 * dt) % 360

    def update(self, dt):
        self.spin(dt)
        self.vy += 3600 * self.gravity * dt
        self.vy -= self.vy * 0.5 * dt
        self.vy = clamp(self.vy, -1000, 1000)
        self.y += self.vy * dt
        if self.y < self.top:                                  # ضربنا السقف
            self.y = self.top
            self.vy = -self.vy * 0.25 if self.vy < -300 else 0
        elif self.y > self.bottom:                             # ضربنا الارض
            self.y = self.bottom
            self.vy = -self.vy * 0.25 if self.vy > 300 else 0

    def onGround(self):
        return self.y >= self.bottom - 0.5 or self.y <= self.top + 0.5

    def draw(self, screen, x=X, y=None):
        y = self.y if y is None else y
        screen.blit(assets.glowOrb, (x - 100, y - 100), special_flags=pygame.BLEND_RGB_ADD)
        pic = pygame.transform.rotozoom(assets.orbImg, self.angle, 1 + 0.06 * math.sin(self.t * 7))
        screen.blit(pic, pic.get_rect(center=(int(x), int(y))))
