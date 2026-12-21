import pygame

import assets


class Button:
    # زر صورة: يكبر لما الماوس فوقه ويصغر لما تضغطه
    def __init__(self, x, y, name, width, action, hover=1.07):
        self.x, self.y = x, y
        self.action = action
        self.normal = assets.load("ui/%s.png" % name, width)
        self.big = assets.load("ui/%s.png" % name, round(width * hover))
        self.small = assets.load("ui/%s.png" % name, round(width * 0.95))
        self.rect = self.normal.get_rect(center=(x, y))
        self.down = False
        self.over = False

    def event(self, e):
        # يرجع True لو انضغط الزر
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            self.down = self.rect.collidepoint(e.pos)
        elif e.type == pygame.MOUSEBUTTONUP and e.button == 1:
            clicked = self.down and self.rect.collidepoint(e.pos)
            self.down = False
            if clicked:
                assets.play("click")
                self.action()
                return True
        return False

    def draw(self, screen):
        self.over = self.rect.collidepoint(pygame.mouse.get_pos())
        pic = self.small if self.down else self.big if self.over else self.normal
        screen.blit(pic, pic.get_rect(center=(self.x, self.y)))


handCursor = False


def updateCursor(buttons):
    # شكل الماوس يد لما يكون فوق زر
    global handCursor
    on = any(b.over for b in buttons)
    if on != handCursor:
        handCursor = on
        try:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND if on else pygame.SYSTEM_CURSOR_ARROW)
        except pygame.error:
            pass
