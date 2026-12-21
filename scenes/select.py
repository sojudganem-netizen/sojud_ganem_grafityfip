import math
import pygame

import assets
from panel import SettingsPanel
from scenes.base import Scene
from settings import *
from ui import Button


class SelectScene(Scene):
    # شاشة اختيار المستوى
    def __init__(self, game):
        Scene.__init__(self, game)
        assets.startMusic()
        self.shakes = {}                                            # اهتزاز الكرت المقفول
        self.rects = [pygame.Rect(105 + i * 370, 168, 330, 480) for i in range(3)]
        self.backBtn = Button(62, 62, "btn_back", 66, self.toHome)
        self.settingsBtn = Button(W - 62, 62, "btn_settings", 78, self.openSettings)
        self.panel = SettingsPanel(game, self.nothing, self.toHome)
        self.buttons = [self.backBtn, self.settingsBtn]

    def nothing(self):
        pass

    def toHome(self):
        self.game.go("home")

    def openSettings(self):
        self.panel.toggle()

    def openLevel(self, i):
        if i < self.game.unlocked:
            assets.play("click")
            self.game.go("intro", i)
        else:
            self.shakes[i] = 0.45
            assets.play("locked")

    def event(self, e):
        if self.panel.event(e):
            return
        if self.eventButtons(e):
            return
        if e.type == pygame.MOUSEBUTTONUP and e.button == 1:
            for i, rect in enumerate(self.rects):
                if rect.collidepoint(e.pos):
                    self.openLevel(i)
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            self.toHome()

    def update(self, dt):
        Scene.update(self, dt)
        for i in list(self.shakes):
            self.shakes[i] -= dt
            if self.shakes[i] <= 0:
                del self.shakes[i]
        self.updateButtons()

    def draw(self, screen):
        screen.blit(assets.homeBg, (0, 0))
        screen.blit(assets.selectShade, (0, 0))
        for i in range(26):                                         # نجوم تلمع
            k = 0.5 + 0.5 * math.sin(self.t * 1.6 + i)
            size = int(8 + 16 * k)
            star = pygame.transform.smoothscale(assets.sparkle, (size, size))
            star.set_alpha(int(50 + 150 * k))
            screen.blit(star, star.get_rect(center=((i * 211 + 47) % W, (i * 97 + 29) % H)))
        screen.blit(assets.titleSelect, assets.titleSelect.get_rect(center=(W // 2, 92)))
        mouse = pygame.mouse.get_pos()
        for i, rect in enumerate(self.rects):
            unlocked = i < self.game.unlocked
            hover = unlocked and rect.collidepoint(mouse)
            dx = int(math.sin(self.shakes[i] * 50) * 8) if i in self.shakes else 0
            lift = -8 if hover else 0
            card = assets.cards[i] if unlocked else assets.cardsLocked[i]
            if hover:
                card = assets.load("ui/card_%d.png" % (i + 1), int(330 * 1.04))
            screen.blit(card, card.get_rect(center=(rect.centerx + dx, rect.centery + lift)))
            cx, top = rect.centerx + dx, rect.y + lift
            if unlocked:
                for j in range(3):                                  # نجوم المستوى
                    star = assets.starFull if j < self.game.stars[i] else assets.starEmpty
                    screen.blit(star, star.get_rect(center=(cx + (j - 1) * 46, top + 122 - (8 if j == 1 else 0))))
            else:
                screen.blit(assets.lockImg, assets.lockImg.get_rect(center=(cx, top + 270)))
        for b in self.buttons:
            b.draw(screen)
        self.panel.draw(screen)
