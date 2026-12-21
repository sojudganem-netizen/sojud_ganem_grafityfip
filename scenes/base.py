import pygame

from ui import updateCursor


class Scene:
    # اي شاشة في اللعبة: event (الضغطات) + update (الحركة) + draw (الرسم)
    shake = 0
    panel = None
    buttons = []

    def __init__(self, game):
        self.game = game
        self.t = 0

    def event(self, e):
        pass

    def update(self, dt):
        self.t += dt

    def draw(self, screen):
        pass

    def eventButtons(self, e):
        # شاشة الاعدادات اولاً ثم الازرار. يرجع True لو احد استلم الضغطة
        if self.panel and self.panel.event(e):
            return True
        return any([b.event(e) for b in self.buttons])

    def updateButtons(self):
        if not self.panel.open:
            updateCursor(self.buttons)
