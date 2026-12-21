import pygame

import assets
from settings import *


class SettingsPanel:
    # شاشة الاعدادات: صورة جاهزة + مفتاحين (موسيقى وصوت) + مناطق الضغط على الازرار
    def __init__(self, game, onLevels, onHome=None):
        self.game = game
        self.open = False
        self.onLevels = onLevels
        self.onHome = onHome
        self.music = assets.toggleOn.get_rect(center=(790, 235))
        self.sound = assets.toggleOn.get_rect(center=(790, 315))
        self.close = pygame.Rect(863, 140, 46, 46)
        self.levels = pygame.Rect(390, 445, 160, 50)
        self.home = pygame.Rect(560, 445, 160, 50)
        self.reset = pygame.Rect(730, 445, 160, 50)
        self.box = pygame.Rect(360, 107, 560, 506)

    def toggle(self):
        self.open = not self.open

    def event(self, e):
        # يرجع True لو الشاشة مفتوحة (تاخذ كل الضغطات)
        if not self.open:
            return False
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            self.open = False
        if e.type == pygame.MOUSEBUTTONUP and e.button == 1:
            pos = e.pos
            if self.music.collidepoint(pos):
                assets.setMusic(not assets.musicOn)
            elif self.sound.collidepoint(pos):
                assets.setSfx(not assets.sfxOn)
            elif self.levels.collidepoint(pos):
                self.open = False
                self.onLevels()
            elif self.home.collidepoint(pos):
                self.open = False
                if self.onHome:
                    self.onHome()
            elif self.reset.collidepoint(pos):
                self.game.resetProgress()
            elif self.close.collidepoint(pos) or not self.box.collidepoint(pos):
                self.open = False
            assets.play("click")
        return True

    def draw(self, screen):
        if self.open:
            screen.blit(assets.settingsScreen, (0, 0))
            screen.blit(assets.toggleOn if assets.musicOn else assets.toggleOff, self.music)
            screen.blit(assets.toggleOn if assets.sfxOn else assets.toggleOff, self.sound)
