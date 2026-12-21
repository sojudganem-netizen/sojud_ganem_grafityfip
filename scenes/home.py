import math
import pygame

import assets
from panel import SettingsPanel
from scenes.base import Scene
from settings import *
from ui import Button


class HomeScene(Scene):
    def __init__(self, game):
        Scene.__init__(self, game)
        assets.startMusic()
        self.playBtn = Button(W // 2, 555, "play_big", 400, self.toLevels, 1.05)
        self.settingsBtn = Button(W - 62, 62, "btn_settings", 78, self.openSettings)
        self.exitBtn = Button(62, 62, "btn_exit", 66, game.quit)
        self.panel = SettingsPanel(game, self.toLevels)
        self.buttons = [self.playBtn, self.settingsBtn, self.exitBtn]

    def toLevels(self):
        self.game.go("levels")

    def openSettings(self):
        self.panel.toggle()

    def event(self, e):
        if self.panel.event(e):
            return
        if e.type == pygame.KEYDOWN:
            if e.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.toLevels()
            elif e.key == pygame.K_ESCAPE:
                self.game.quit()
        self.eventButtons(e)

    def update(self, dt):
        Scene.update(self, dt)
        self.updateButtons()

    def draw(self, screen):
        screen.blit(assets.homeBg, (0, 0))
        screen.blit(assets.homeShade, (0, 0))
        for i in range(34):                                         # نجوم تلمع
            k = 0.5 + 0.5 * math.sin(self.t * 1.8 + i)
            size = int(10 + 22 * k * (1 if i % 3 else 1.4))
            star = pygame.transform.smoothscale(assets.sparkle, (size, size))
            star.set_alpha(int(60 + 170 * k))
            screen.blit(star, star.get_rect(center=((i * 173 + 31) % W, (i * 79 + 23) % 420)))
        screen.blit(assets.logo, assets.logo.get_rect(center=(W // 2, 215)))
        for b in self.buttons:
            b.draw(screen)
        self.panel.draw(screen)
