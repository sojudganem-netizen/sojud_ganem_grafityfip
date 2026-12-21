import math
import random
import pygame

import assets


class Particle:
    def __init__(self, x, y, vx, vy, life, color, size, gravity):
        self.x, self.y, self.vx, self.vy = x, y, vx, vy
        self.life = self.maxLife = life
        self.color = color
        self.size = size
        self.gravity = gravity

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy += self.gravity * dt
        self.life -= dt

    def draw(self, screen):
        r = max(1, int(self.size * self.life / self.maxLife))
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), r)


class Particles:
    # مجموعة جزيئات: شرارات، انفجار، احتفال
    def __init__(self):
        self.items = []

    def clear(self):
        self.items = []

    def emit(self, x, y, vx, vy, life, color, size, gravity=0):
        self.items.append(Particle(x, y, vx, vy, life, color, size, gravity))

    def burst(self, x, y, colors, n, speed, life=0.6, size=6, gravity=0):
        for _ in range(n):
            angle = random.uniform(0, math.tau)
            v = random.uniform(speed * 0.3, speed)
            self.emit(x, y, math.cos(angle) * v, math.sin(angle) * v, random.uniform(life * 0.6, life),
                      random.choice(colors), size, gravity)

    def update(self, dt):
        for p in self.items:
            p.update(dt)
        self.items = [p for p in self.items if p.life > 0]

    def draw(self, screen):
        for p in self.items:
            p.draw(screen)


class Trail:
    # الاثر البنفسجي وراء الكرة
    def __init__(self):
        self.points = []

    def clear(self):
        self.points = []

    def add(self, wx, y):
        self.points.append((wx, y))
        while len(self.points) > 2 and wx - self.points[0][0] > 320:
            self.points.pop(0)

    def draw(self, screen, cam):
        head = self.points[-1][0] if self.points else 0
        for i in range(len(self.points) - 1, 0, -1):
            x1, y1 = self.points[i]
            x0, y0 = self.points[i - 1]
            steps = max(1, int(math.hypot(x1 - x0, y1 - y0) / 5))
            for k in range(steps):
                x = x1 - (x1 - x0) * k / steps
                y = y1 - (y1 - y0) * k / steps
                dot = assets.trailDots[int(min(1, (head - x) / 320) * 23)]
                r = dot.get_width() // 2
                screen.blit(dot, (x - cam - r, y - r), special_flags=pygame.BLEND_RGB_ADD)
