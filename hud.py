import assets
from settings import *
from utils import drawText


class HUD:
    # شريط المعلومات فوق: اسم المستوى والعملات والتقدم والمحاولات
    def draw(self, screen, levelNo, name, progress, coins, total, attempt):
        drawText(screen, "LEVEL %d - %s" % (levelNo, name), assets.fontSmall, LILAC, topleft=(112, 5))
        screen.blit(assets.coinSmall, (112, 34))
        drawText(screen, "%d / %d" % (coins, total), assets.fontSmall, WHITE, topleft=(152, 40))
        track = assets.progressTrack.get_rect(center=(W // 2, 35))
        screen.blit(assets.progressTrack, track)
        screen.blit(assets.progressFill, (track.x + 8, track.y + 6), (0, 0, int(452 * progress), 18))
        drawText(screen, "%d%%" % int(progress * 100), assets.fontSmall, WHITE, center=(W // 2, 63))
        drawText(screen, "ATTEMPT %d" % attempt, assets.fontSmall, LILAC, topright=(W - 112, 38))
