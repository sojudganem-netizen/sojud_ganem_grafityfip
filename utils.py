import pygame


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def lerp(a, b, t):
    return a + (b - a) * t


def lerpColor(c1, c2, t):
    return tuple(int(lerp(c1[i], c2[i], t)) for i in range(3))


def radialGlow(radius, color, strength=0.6):
    # دائرة متوهجة (تنرسم بـ BLEND_RGB_ADD)
    pic = pygame.Surface((radius * 2, radius * 2))
    for r in range(radius, 0, -2):
        k = (1 - r / radius) ** 2 * strength
        pygame.draw.circle(pic, tuple(min(255, int(c * k)) for c in color), (radius, radius), r)
    return pic


def drawText(screen, text, font, color, center=None, topleft=None, topright=None, shadow=None, alpha=255):
    pic = font.render(text, True, color)
    pic.set_alpha(alpha)
    rect = pic.get_rect()
    if center:
        rect.center = center
    elif topleft:
        rect.topleft = topleft
    elif topright:
        rect.topright = topright
    if shadow:
        back = font.render(text, True, shadow)
        back.set_alpha(alpha)
        screen.blit(back, rect.move(3, 3))
    screen.blit(pic, rect)


def circleRect(cx, cy, r, rx, ry, rw, rh):
    # هل الدائرة (اللاعب) لمست المستطيل؟
    nx = clamp(cx, rx, rx + rw)
    ny = clamp(cy, ry, ry + rh)
    return (cx - nx) ** 2 + (cy - ny) ** 2 < r * r
