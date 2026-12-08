from settings import RED
from screens.result_screen import draw_result_screen


def draw_game_over(screen, score, level):

    draw_result_screen(
        screen,
        "FIM DE JOGO",
        score,
        level,
        RED
    )