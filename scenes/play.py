import random
import pygame

import assets
import levels
from effects import Particles, Trail
from hud import HUD
from level import Level
from panel import SettingsPanel
from player import Player
from scenes.base import Scene
from settings import *
from ui import Button
from utils import drawText


class PlayScene(Scene):
    def __init__(self, game, index, attempt=1):
        Scene.__init__(self, game)
        self.index = index
        self.attempt = attempt
        self.player = Player()
        self.trail = Trail()
        self.particles = Particles()
        self.hud = HUD()
        self.backBtn = Button(54, 40, "btn_back", 52, self.toLevels)
        self.settingsBtn = Button(W - 54, 40, "btn_settings", 58, self.openSettings)
        self.panel = SettingsPanel(game, self.toLevels, self.toHome)
        self.buttons = [self.backBtn, self.settingsBtn]
        self.restart()

    def restart(self):
        self.level = Level(self.index)
        self.player.reset()
        self.trail.clear()
        self.particles.clear()
        self.cam = 0
        self.state = "playing"          # playing / dead / won
        self.timer = 0
        self.elapsed = 0
        self.coinsGot = 0

    def progress(self):
        return min(1, (self.cam + X) / self.level.length)

    def toLevels(self):
        self.game.go("levels")

    def toHome(self):
        self.game.go("home")

    def openSettings(self):
        self.panel.toggle()

    def event(self, e):
        if self.panel.event(e):
            return
        if self.eventButtons(e):
            return
        onButton = e.type == pygame.MOUSEBUTTONDOWN and (self.backBtn.rect.collidepoint(e.pos) or self.settingsBtn.rect.collidepoint(e.pos))
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            self.toLevels()
            return
        click = e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 and not onButton
        key = e.type == pygame.KEYDOWN and e.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_RETURN)
        if self.state == "playing" and (click or key):          # كليك او Space = قلب الجاذبية
            self.player.flip()

    def die(self):
        self.particles.burst(X, self.player.y, ORB_COLORS, 54, 560, 0.9, 8, 700)
        assets.play("death")
        self.state, self.timer, self.shake = "dead", 0.9, 0.3

    def update(self, dt):
        if self.panel.open:
            return
        self.updateButtons()
        self.particles.update(dt)
        self.shake = max(0, self.shake - dt)
        if self.state == "dead":
            self.timer -= dt
            if self.timer <= 0:
                self.attempt += 1
                self.restart()
        elif self.state == "playing":
            self.elapsed += dt
            self.cam += self.level.speed * dt
            wx = self.cam + X                                   # مكان اللاعب في العالم
            self.level.update(dt, wx)
            self.player.update(dt)
            self.effects()
            if self.level.hit(wx, self.player.y):
                self.die()
                return
            for c in self.level.collect(wx, self.player.y):
                self.coinsGot += 1
                assets.play("coin")
                self.particles.burst(c.x - self.cam, c.y, (COIN, WHITE, LIME), 12, 260, 0.45, 5)
            if wx >= self.level.length:
                self.state = "won"
                self.particles.burst(W / 2, 360, (YELLOW, PINK, LIME, LILAC, WHITE), 90, 700, 1.2, 8, 300)
                self.game.go("win", self)

    def effects(self):
        # شرارات وراء الكرة + اثر
        p = self.player
        speed = self.level.speed
        self.trail.add(self.cam + X, p.y)
        for _ in range(1 + int(abs(p.vy) / 350)):
            self.particles.emit(X - 17, p.y + random.uniform(-17, 17), -speed * random.uniform(0.35, 0.8),
                                random.uniform(-50, 50) - p.vy * 0.15, random.uniform(0.25, 0.5),
                                random.choice(ORB_COLORS), random.choice((3, 4, 5)))
        if p.onGround():                                        # غبار لما تمشي على الارض او السقف
            edge = p.y + 28 if p.y > 300 else p.y - 28
            for _ in range(2):
                self.particles.emit(X - 28 + random.uniform(-6, 6), edge, -speed * random.uniform(0.3, 0.7),
                                    random.uniform(-60, 60) * (-1 if p.y > 300 else 1), 0.3, WHITE, 3)

    def draw(self, screen):
        screen.blit(assets.worlds[self.index], (0, 0))
        screen.blit(assets.worldVeil, (0, 0))
        screen.blit(assets.boundary, (0, CEIL - 14))
        screen.blit(assets.boundary, (0, FLOOR - 14))
        self.level.draw(screen, self.cam)
        self.particles.draw(screen)
        if self.state != "dead":
            self.trail.draw(screen, self.cam)
            self.player.draw(screen)
        self.hud.draw(screen, self.index + 1, self.level.name, self.progress(), self.coinsGot, len(self.level.coins), self.attempt)
        if self.state != "won":
            for b in self.buttons:
                b.draw(screen)
        if self.attempt == 1 and self.elapsed < 3.2 and self.state == "playing":                # اسم المستوى في البداية
            t = self.elapsed
            pic = assets.title(levels.levelMaps[self.index]).copy()
            pic.set_alpha(int(255 * max(0, min(1, t / 0.5, (3.2 - t) / 0.7))))
            screen.blit(pic, pic.get_rect(center=(W // 2, 235 - int((1 - min(1, t / 0.5)) * 30))))
        if self.elapsed < 5 and self.state == "playing":
            drawText(screen, "CLICK = FLIP GRAVITY     FAST TAPS = HOVER", assets.fontMid, WHITE,
                     center=(W // 2, FLOOR - 60), shadow=(90, 40, 190), alpha=int(255 * min(1, 5 - self.elapsed)))
        self.panel.draw(screen)
