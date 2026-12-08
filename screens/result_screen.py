import pygame

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    DARK_PURPLE,
    NEON_LILAC,
    WHITE
)


def draw_result_screen(screen, title, score, level, accent):

    overlay = pygame.Surface(
        (SCREEN_WIDTH, SCREEN_HEIGHT),
        pygame.SRCALPHA
    )
    overlay.fill((5, 3, 12, 190))
    screen.blit(overlay, (0, 0))

    panel = pygame.Rect(
        90,
        SCREEN_HEIGHT // 2 - 135,
        SCREEN_WIDTH - 180,
        270
    )
    pygame.draw.rect(
        screen,
        (18, 10, 30),
        panel,
        border_radius=24
    )
    pygame.draw.rect(
        screen,
        DARK_PURPLE,
        panel,
        width=2,
        border_radius=24
    )
    pygame.draw.line(
        screen,
        accent,
        (panel.left + 36, panel.top + 4),
        (panel.right - 36, panel.top + 4),
        4
    )

    title_text = pygame.font.SysFont(
        "Arial", 52, bold=True
    ).render(title, True, accent)
    score_text = pygame.font.SysFont(
        "Arial", 24, bold=True
    ).render(
        f"PONTUACAO: {score}     FASE: {level}",
        True,
        WHITE
    )
    controls_text = pygame.font.SysFont(
        "Arial", 18
    ).render(
        "R - JOGAR DE NOVO     M - MENU     ESC - SAIR",
        True,
        NEON_LILAC
    )

    screen.blit(
        title_text,
        title_text.get_rect(
            center=(SCREEN_WIDTH // 2, panel.top + 86)
        )
    )
    screen.blit(
        score_text,
        score_text.get_rect(
            center=(SCREEN_WIDTH // 2, panel.top + 150)
        )
    )
    screen.blit(
        controls_text,
        controls_text.get_rect(
            center=(SCREEN_WIDTH // 2, panel.top + 216)
        )
    )
