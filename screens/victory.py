from settings import NEON_LILAC
from screens.result_screen import draw_result_screen


def draw_victory(screen, score, level):

    draw_result_screen(
        screen,
        "VITORIA!",
        score,
        level,
        NEON_LILAC
    )