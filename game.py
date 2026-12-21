import pygame

import assets
from scenes.home import HomeScene
from scenes.intro import IntroScene
from scenes.play import PlayScene
from scenes.select import SelectScene
from scenes.win import WinScene
from settings import *

SCENES = {"home": HomeScene, "levels": SelectScene, "intro": IntroScene, "play": PlayScene, "win": WinScene}


class Game:
    def __init__(self):
        self.clock = pygame.time.Clock()
        self.running = True
        self.unlocked = 1                   # عدد المستويات المفتوحة
        self.stars = [0, 0, 0]              # نجوم كل مستوى
        self.scene = HomeScene(self)

    def go(self, name, *args):
        # الانتقال لشاشة ثانية
        self.scene = SCENES[name](self, *args)

    def record(self, level, earned):
        self.stars[level] = max(self.stars[level], earned)
        self.unlocked = min(3, max(self.unlocked, level + 2))

    def resetProgress(self):
        self.unlocked = 1
        self.stars = [0, 0, 0]

    def quit(self):
        self.running = False

    def run(self):
        while self.running:
            dt = min(self.clock.tick(FPS) / 1000, 1 / 30)
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    self.quit()
                else:
                    self.scene.event(e)
            self.scene.update(dt)
            self.scene.draw(screen)
            if self.scene.shake > 0:                                # هز الشاشة لما نموت
                copy = screen.copy()
                screen.fill((8, 5, 24))
                screen.blit(copy, (pygame.time.get_ticks() % 13 - 6, pygame.time.get_ticks() % 11 - 5))
            pygame.display.flip()
        pygame.quit()
