import pygame

pygame.init()

W, H = 1280, 720
FPS = 60
screen = pygame.display.set_mode((W, H), pygame.SCALED | pygame.RESIZABLE)   # SCALED = تكبير النافذة تلقائي
pygame.display.set_caption("Gravity Flip")

CEIL, FLOOR = 72, 648          # السقف والارض
X = 280                        # مكان اللاعب على الشاشة (ثابت)

WHITE = (255, 255, 255)
YELLOW = (255, 210, 63)
COIN = (255, 241, 118)
LIME = (184, 243, 74)
LILAC = (179, 136, 255)
PINK = (255, 120, 200)
ORB_COLORS = (LILAC, PINK, WHITE, (190, 90, 255), (235, 170, 255))

# لون توهج العقبات في كل مستوى
THEME_COLORS = {"neon_city": (255, 64, 122), "ice": (60, 200, 255), "toxic": (80, 215, 160)}
