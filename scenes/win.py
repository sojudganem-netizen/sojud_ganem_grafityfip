import math
import pygame

import assets
from scenes.base import Scene
from settings import *
from ui import Button, updateCursor


class WinScene(Scene):
    # شاشة الفوز: نجوم + عدد العملات + ازرار
    def __init__(self, game, play):
        Scene.__init__(self, game)
        self.play = play
        total = len(play.level.coins)
        self.score = play.coinsGot
        self.earned = 3 if self.score == total else 2 if self.score >= total / 2 else 1 if self.score > 0 else 0
        game.record(play.index, self.earned)
        self.hasNext = play.index < 2
        assets.play("win")
        self.stars = []
        for i, (x, y, size, angle) in enumerate(((W // 2 - 118, 206, 92, 12), (W // 2, 178, 118, 0), (W // 2 + 118, 206, 92, -12))):
            pic = assets.load("ui/star_full.png" if i < self.earned else "ui/star_empty.png", size)
            pic = pygame.transform.rotozoom(pic, angle, 1)
            self.stars.append((pic, pic.get_rect(center=(x, y))))
        self.homeBtn = Button(W // 2 - 130, 558, "win_home", 230, self.toLevels, 1.0)
        self.mainBtn = Button(W // 2 + 130, 558, "win_next" if self.hasNext else "win_replay", 230, self.main, 1.0)
        self.buttons = [self.homeBtn, self.mainBtn]

    def toLevels(self):
        self.game.go("levels")

    def replay(self):
        self.game.go("play", self.play.index, 1)

    def main(self):
        # التالي او اعادة
        if self.hasNext:
            self.game.go("intro", self.play.index + 1)
        else:
            self.replay()

    def event(self, e):
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_r:
                self.replay()
            elif e.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.main()
            elif e.key == pygame.K_ESCAPE:
                self.toLevels()
            return
        self.eventButtons(e)

    def update(self, dt):
        Scene.update(self, dt)
        self.play.cam += 120 * dt                                   # الخلفية تكمل تتحرك
        self.play.particles.update(dt)
        self.play.player.spin(dt)
        updateCursor(self.buttons)

    def draw(self, screen):
        self.play.draw(screen)
        screen.blit(assets.winVeil, (0, 0))
        for i in range(22):                                         # نجوم تلمع
            k = 0.5 + 0.5 * math.sin(self.t * 2 + i)
            star = assets.sparkle30
            star.set_alpha(int(50 + 170 * k))
            screen.blit(star, star.get_rect(center=((i * 197 + 61) % W, (i * 83 + 17) % H)))
        screen.blit(assets.winMsg[self.earned], assets.winMsg[0].get_rect(center=(W // 2, 322)))
        for pic, rect in self.stars:
            screen.blit(pic, rect)
        screen.blit(assets.winScore, assets.winScore.get_rect(center=(W // 2, 456)))
        x = W // 2 + 126 - len(str(self.score)) * 24                  # رقم العملات بصور الارقام
        for ch in str(self.score):
            screen.blit(assets.digits[int(ch)], (x, 456 - 19))
            x += 24
        for b in self.buttons:
            b.draw(screen)
