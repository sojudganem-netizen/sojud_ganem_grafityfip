import math
import pygame

import assets
from settings import *
from utils import circleRect


class Obstacle:
    width = 0

    def __init__(self, x):
        self.x = x

    def update(self, t):
        pass

    def hit(self, cx, cy, r):
        return False

    def draw(self, screen, cam, t):
        pass


class Spike(Obstacle):
    def __init__(self, x, side, n):
        Obstacle.__init__(self, x)
        self.side = side
        self.n = n
        self.width = n * 46

    def hit(self, cx, cy, r):
        y = FLOOR - 34 if self.side == "floor" else CEIL
        for i in range(self.n):
            if circleRect(cx, cy, r, self.x + i * 46 + 13, y, 20, 34):
                return True
        return False

    def draw(self, screen, cam, t):
        pic = assets.spikeFloor if self.side == "floor" else assets.spikeCeil
        y = FLOOR - 46 if self.side == "floor" else CEIL
        for i in range(self.n):
            sx = self.x + i * 46 - cam
            screen.blit(assets.glowObst, (sx + 23 - 54, y + 23 - 54), special_flags=pygame.BLEND_RGB_ADD)
            screen.blit(pic, (sx, y))


class PopSpike(Obstacle):
    # اشواك تطلع وتنزل
    def __init__(self, x, side, n, freq, phase):
        Obstacle.__init__(self, x)
        self.side = side
        self.n = n
        self.freq = freq
        self.phase = phase
        self.width = n * 46
        self.ext = 1.0

    def update(self, t):
        e = 0.5 + 0.5 * math.sin(t * self.freq + self.phase)
        self.ext = e * e * (3 - 2 * e)

    def hit(self, cx, cy, r):
        h = 34 * self.ext
        if h < 6:
            return False
        y = FLOOR - h if self.side == "floor" else CEIL
        for i in range(self.n):
            if circleRect(cx, cy, r, self.x + i * 46 + 13, y, 20, h):
                return True
        return False

    def draw(self, screen, cam, t):
        pic = assets.spikeFloor if self.side == "floor" else assets.spikeCeil
        y = FLOOR - 46 * self.ext if self.side == "floor" else CEIL - 46 * (1 - self.ext)
        screen.set_clip(pygame.Rect(0, CEIL, W, FLOOR - CEIL))      # ما تطلع بره الملعب
        for i in range(self.n):
            sx = self.x + i * 46 - cam
            if self.ext > 0.25:
                screen.blit(assets.glowObst, (sx + 23 - 54, y + 23 - 54), special_flags=pygame.BLEND_RGB_ADD)
            screen.blit(pic, (sx, y))
        screen.set_clip(None)


class Pillar(Obstacle):
    width = 70

    def __init__(self, x, side, h):
        Obstacle.__init__(self, x)
        self.side = side
        self.h = h

    def hit(self, cx, cy, r):
        y = FLOOR - self.h if self.side == "floor" else CEIL
        return circleRect(cx, cy, r, self.x + 3, y, 64, self.h)

    def draw(self, screen, cam, t):
        y = FLOOR - self.h if self.side == "floor" else CEIL
        screen.blit(assets.block(70, self.h, self.side, assets.capImg), (self.x - cam, y))


class PistonPillar(Pillar):
    # عمود يطول ويقصر
    def __init__(self, x, side, h, drop, freq, phase):
        Pillar.__init__(self, x, side, h)
        self.maxH = h
        self.drop = drop
        self.freq = freq
        self.phase = phase

    def update(self, t):
        e = 0.5 + 0.5 * math.sin(t * self.freq + self.phase)
        self.h = int(self.maxH * (1 - self.drop * e))


class Gate(Obstacle):
    # بوابة: لازم تعدي من الفتحة
    width = 76

    def __init__(self, x, center, gap):
        Obstacle.__init__(self, x)
        self.center = center
        self.gap = gap

    def hit(self, cx, cy, r):
        top = self.center - self.gap / 2
        bottom = self.center + self.gap / 2
        return (circleRect(cx, cy, r, self.x + 3, CEIL, 70, top - CEIL) or
                circleRect(cx, cy, r, self.x + 3, bottom, 70, FLOOR - bottom))

    def draw(self, screen, cam, t):
        top = self.center - self.gap / 2
        bottom = self.center + self.gap / 2
        screen.blit(assets.block(76, top - CEIL, "ceil", assets.capImg), (self.x - cam, CEIL))
        screen.blit(assets.block(76, FLOOR - bottom, "floor", assets.capImg), (self.x - cam, bottom))


class Crusher(Obstacle):
    # سحّاقة: الفتحة تضيق وتوسع
    width = 76

    def __init__(self, x, center, gapMin, gapMax, freq, phase):
        Obstacle.__init__(self, x)
        self.center = center
        self.gapMin = gapMin
        self.gapMax = gapMax
        self.freq = freq
        self.phase = phase
        self.gap = gapMax

    def update(self, t):
        e = 0.5 + 0.5 * math.sin(t * self.freq + self.phase)
        self.gap = self.gapMax - (self.gapMax - self.gapMin) * e

    def hit(self, cx, cy, r):
        top = self.center - self.gap / 2
        bottom = self.center + self.gap / 2
        return (circleRect(cx, cy, r, self.x + 3, CEIL, 70, top - CEIL) or
                circleRect(cx, cy, r, self.x + 3, bottom, 70, FLOOR - bottom))

    def draw(self, screen, cam, t):
        top = self.center - self.gap / 2
        bottom = self.center + self.gap / 2
        screen.blit(assets.block(76, int(top - CEIL) // 6 * 6 + 6, "ceil", assets.crusherCapImg), (self.x - cam, CEIL))
        h = int(FLOOR - bottom) // 6 * 6 + 6
        screen.blit(assets.block(76, h, "floor", assets.crusherCapImg), (self.x - cam, FLOOR - h))


class Saw(Obstacle):
    # منشار او لغم يتحرك فوق وتحت
    def __init__(self, x, r, y0, amp, freq, phase, kind):
        Obstacle.__init__(self, x)
        self.r = r
        self.y0 = y0
        self.amp = amp
        self.freq = freq
        self.phase = phase
        self.kind = kind
        self.width = 2 * r
        self.y = y0

    def update(self, t):
        self.y = self.y0 + self.amp * math.sin(t * self.freq + self.phase)

    def hit(self, cx, cy, r):
        return (cx - (self.x + self.r)) ** 2 + (cy - self.y) ** 2 < (self.r * 0.85 + r) ** 2

    def draw(self, screen, cam, t):
        size = self.r * 2 + 6
        screen.blit(assets.glowObst, (int(self.x + self.r - cam) - 54, self.y - 54), special_flags=pygame.BLEND_RGB_ADD)
        if self.kind == "mine":
            pic = pygame.transform.rotozoom(assets.scaled(assets.mineImg, size, size), math.degrees(t * 1.6), 1 + 0.05 * math.sin(t * 6))
        else:
            pic = pygame.transform.rotate(assets.scaled(assets.sawImg, size, size), -math.degrees(t * 7))
        screen.blit(pic, pic.get_rect(center=(int(self.x + self.r - cam), int(self.y))))


class Laser(Obstacle):
    # ليزر: ينطفي ويشتغل
    width = 76

    def __init__(self, x, side, h, freq, phase):
        Obstacle.__init__(self, x)
        self.side = side
        self.h = h
        self.freq = freq
        self.phase = phase
        self.state = "off"

    def update(self, t):
        p = (t * self.freq + self.phase) % 1
        self.state = "off" if p < 0.40 else "warn" if p < 0.55 else "on"

    def top(self, length):
        return FLOOR - length if self.side == "floor" else CEIL

    def hit(self, cx, cy, r):
        if circleRect(cx, cy, r, self.x + 8, self.top(32), 60, 32):          # راس الليزر
            return True
        return self.state == "on" and circleRect(cx, cy, r, self.x + 28, self.top(self.h), 20, self.h)

    def draw(self, screen, cam, t):
        sx = self.x - cam
        head = assets.laserHeadFlip if self.side == "floor" else assets.laserHead
        beamLen = self.h - 32 + 8
        if self.state != "off" and beamLen > 4:
            beam = assets.scaled(assets.laserBeam, 36, beamLen)
            beam.set_alpha(255 if self.state == "on" else 70 + int(70 * math.sin(t * 40) ** 2))
            by = FLOOR - 32 - beamLen + 8 if self.side == "floor" else CEIL + 32 - 8
            screen.blit(beam, (sx + 20, by))
            if self.state == "on":
                ty = by if self.side == "floor" else by + beamLen
                screen.blit(assets.laserTip, assets.laserTip.get_rect(center=(int(sx + 38), int(ty))))
        screen.blit(head, (sx, FLOOR - head.get_height() if self.side == "floor" else CEIL))


class IceStab(Obstacle):
    # رمح جليد: يهتز وبعدها يطلع بسرعة
    width = 70

    def __init__(self, x, side, maxLen, freq, phase):
        Obstacle.__init__(self, x)
        self.side = side
        self.maxLen = maxLen
        self.base = int(maxLen * 0.2)
        self.freq = freq
        self.phase = phase
        self.length = self.base
        self.shake = 0

    def update(self, t):
        p = (t * self.freq + self.phase) % 1
        self.shake = 0
        if p < 0.45:
            self.length = self.base
        elif p < 0.65:
            self.length = self.base
            self.shake = math.sin(t * 90) * 3
        elif p < 0.73:
            k = (p - 0.65) / 0.08
            self.length = self.base + (self.maxLen - self.base) * (1 - (1 - k) ** 3)
        elif p < 0.90:
            self.length = self.maxLen
        else:
            self.length = self.maxLen - (self.maxLen - self.base) * (p - 0.90) / 0.10

    def hit(self, cx, cy, r):
        length = self.length * 0.92
        y = FLOOR - length if self.side == "floor" else CEIL
        return circleRect(cx, cy, r, self.x + 20, y, 30, length)

    def draw(self, screen, cam, t):
        pic = assets.stabFloor if self.side == "floor" else assets.stabCeil
        y = FLOOR - self.length if self.side == "floor" else CEIL + self.length - pic.get_height()
        sx = self.x - cam + self.shake
        screen.set_clip(pygame.Rect(0, CEIL, W, FLOOR - CEIL))
        screen.blit(assets.glowObst, (sx + 35 - 54, (y if self.side == "floor" else y + pic.get_height()) - 54), special_flags=pygame.BLEND_RGB_ADD)
        screen.blit(pic, (sx, y))
        screen.set_clip(None)


class Spinner(Obstacle):
    # مروحة تدور
    def __init__(self, x, half, y0, speed, phase):
        Obstacle.__init__(self, x)
        self.half = half
        self.y0 = y0
        self.speed = speed
        self.phase = phase
        self.width = 2 * half
        self.angle = phase

    def update(self, t):
        self.angle = self.phase + t * self.speed

    def hit(self, cx, cy, r):
        mx, my = self.x + self.half, self.y0
        if (cx - mx) ** 2 + (cy - my) ** 2 < (26 + r) ** 2:                  # المركز
            return True
        ex, ey = math.cos(self.angle) * self.half, math.sin(self.angle) * self.half
        px, py = cx - mx, cy - my
        k = max(-1, min(1, (px * ex + py * ey) / (ex * ex + ey * ey)))      # اقرب نقطة على الذراع
        return (px - ex * k) ** 2 + (py - ey * k) ** 2 < (30 * 0.42 + r) ** 2

    def draw(self, screen, cam, t):
        sx, sy = int(self.x + self.half - cam), int(self.y0)
        screen.blit(assets.glowObst, (sx - 54, sy - 54), special_flags=pygame.BLEND_RGB_ADD)
        bar = pygame.transform.rotate(assets.scaled(assets.spinnerBar, self.half * 2, assets.spinnerBar.get_height()), -math.degrees(self.angle))
        screen.blit(bar, bar.get_rect(center=(sx, sy)))
        hub = pygame.transform.rotate(assets.spinnerHub, -math.degrees(self.angle) * 0.5)
        screen.blit(hub, hub.get_rect(center=(sx, sy)))
