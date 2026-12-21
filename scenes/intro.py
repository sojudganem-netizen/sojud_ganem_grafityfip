import math
import pygame

import assets
import levels
from effects import Trail
from panel import SettingsPanel
from player import Player
from scenes.base import Scene
from settings import *
from ui import Button
from utils import drawText


class IntroScene(Scene):
    # شاشة قبل المستوى: الكرة تطير وتنتظر ضغطة للبداية
    def __init__(self, game, index):
        Scene.__init__(self, game)
        self.index = index
        self.cam = 0
        self.player = Player()
        self.trail = Trail()
        self.backBtn = Button(62, 62, "btn_back", 66, self.toLevels)
        self.settingsBtn = Button(W - 62, 62, "btn_settings", 78, self.openSettings)
        self.panel = SettingsPanel(game, self.toLevels)
        self.buttons = [self.backBtn, self.settingsBtn]

    def toLevels(self):
        self.game.go("levels")

    def openSettings(self):
        self.panel.toggle()

    def start(self):
        self.game.go("play", self.index)

    def event(self, e):
        if self.panel.event(e):
            return
        if self.eventButtons(e):
            return
        if e.type == pygame.MOUSEBUTTONUP and e.button == 1:
            self.start()
        elif e.type == pygame.KEYDOWN:
            if e.key in (pygame.K_SPACE, pygame.K_RETURN):
                self.start()
            elif e.key == pygame.K_ESCAPE:
                self.toLevels()

    def update(self, dt):
        Scene.update(self, dt)
        if self.panel.open:
            return
        self.cam += 220 * dt
        self.player.spin(dt)
        self.trail.add(self.cam + W // 2, H // 2 + math.sin(self.t * 2.3) * 35)
        self.updateButtons()

    def draw(self, screen):
        y = H // 2 + math.sin(self.t * 2.3) * 35
        screen.blit(assets.worlds[self.index], (0, 0))
        screen.blit(assets.worldVeil, (0, 0))
        screen.blit(assets.boundary, (0, CEIL - 14))
        screen.blit(assets.boundary, (0, FLOOR - 14))
        self.trail.draw(screen, self.cam)
        self.player.draw(screen, W // 2, y)
        drawText(screen, "GRAVITY FLIP", assets.fontBig, WHITE, center=(W // 2, 130), shadow=(75, 20, 130))
        drawText(screen, "LEVEL %d - %s" % (self.index + 1, levels.levelNames[self.index]), assets.fontMid, WHITE,
                 center=(W // 2, 190), shadow=(75, 20, 130))
        drawText(screen, "CLICK TO START  |  CLICK = FLIP GRAVITY", assets.fontSmall, WHITE,
                 center=(W // 2, FLOOR - 38), shadow=(55, 15, 110))
        for b in self.buttons:
            b.draw(screen)
        self.panel.draw(screen)
