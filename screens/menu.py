
import pygame
import random

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BACKGROUND,
    DARK_PURPLE,
    NEON_PINK,
    NEON_BLUE,
    NEON_PURPLE,
    NEON_LILAC
)

from game.assets import load_background


class Menu:

    def __init__(self):

        self.font_title = pygame.font.SysFont(
            "Arial", 62, bold=True
        )

        self.font_subtitle = pygame.font.SysFont(
            "Arial", 21
        )

        self.font_button = pygame.font.SysFont(
            "Arial", 25, bold=True
        )

        self.font_controls = pygame.font.SysFont(
            "Arial", 17
        )

        self.font_label = pygame.font.SysFont(
            "Arial", 15, bold=True
        )

        self.background = load_background(
            (SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        self.panel = pygame.Rect(
            115, 55,
            SCREEN_WIDTH - 230,
            SCREEN_HEIGHT - 110
        )

        self.panel_surface = pygame.Surface(
            self.panel.size,
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            self.panel_surface,
            (15, 10, 28, 205),
            self.panel_surface.get_rect(),
            border_radius=24
        )

        self.play_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 135, 320, 270, 58
        )

        self.settings_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 135, 395, 270, 58
        )

        self.exit_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 135, 470, 270, 54
        )

        self.particles = []

        for _ in range(35):

            self.particles.append({
                "x": random.randint(0, SCREEN_WIDTH),
                "y": random.randint(0, SCREEN_HEIGHT),
                "radius": random.randint(1, 3),
                "speed": random.uniform(0.2, 0.7),
                "alpha": random.randint(40, 130)
            })

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_RETURN:
                return "start"

            if event.key == pygame.K_ESCAPE:
                return "quit"

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if self.play_button.collidepoint(event.pos):
                return "start"

            if self.settings_button.collidepoint(event.pos):
                return "settings"

            if self.exit_button.collidepoint(event.pos):
                return "quit"

        return None

    def draw_particles(self, screen):

        for particle in self.particles:

            particle["y"] -= particle["speed"]

            if particle["y"] < -5:
                particle["y"] = SCREEN_HEIGHT + 5
                particle["x"] = random.randint(0, SCREEN_WIDTH)

            surface = pygame.Surface(
                (12, 12),
                pygame.SRCALPHA
            )

            pygame.draw.circle(
                surface,
                (170, 90, 255, particle["alpha"]),
                (6, 6),
                particle["radius"]
            )

            screen.blit(
                surface,
                (
                    int(particle["x"]) - 6,
                    int(particle["y"]) - 6
                )
            )

    def draw_panel(self, screen):

        screen.blit(self.panel_surface, self.panel.topleft)

        pygame.draw.rect(
            screen,
            DARK_PURPLE,
            self.panel,
            width=2,
            border_radius=24
        )

        pygame.draw.line(
            screen,
            NEON_PURPLE,
            (self.panel.left + 38, self.panel.top + 4),
            (self.panel.right - 38, self.panel.top + 4),
            3
        )

    def draw_button(self, screen, rect, text, color):

        hover = rect.collidepoint(pygame.mouse.get_pos())

        fill = color if hover else (25, 15, 38)

        pygame.draw.rect(
            screen, fill, rect, border_radius=12
        )

        pygame.draw.rect(
            screen, color, rect, width=2, border_radius=12
        )

        text_surface = self.font_button.render(
            text, True, BACKGROUND if hover else color
        )

        screen.blit(
            text_surface,
            text_surface.get_rect(center=rect.center)
        )

    def draw_main(self, screen):

        label = self.font_label.render(
            "ARCADE  /  SNAKE SURVIVAL",
            True,
            NEON_LILAC
        )

        screen.blit(
            label,
            label.get_rect(center=(SCREEN_WIDTH // 2, 105))
        )

        title = self.font_title.render(
            "SNAKE EVOLUTION",
            True,
            NEON_PINK
        )

        title_rect = title.get_rect(
            center=(SCREEN_WIDTH // 2, 180)
        )

        shadow = self.font_title.render(
            "SNAKE EVOLUTION",
            True,   
            DARK_PURPLE
        )

        screen.blit(shadow, title_rect.move(3, 3))
        screen.blit(title, title_rect)

        subtitle = self.font_subtitle.render(
            "EVOLUA. SOBREVIVA. DOMINE.",
            True,
            NEON_LILAC
        )

        screen.blit(
            subtitle,
            subtitle.get_rect(center=(SCREEN_WIDTH // 2, 235))
        )

        self.draw_button(
            screen, self.play_button, "JOGAR", NEON_PINK
        )

        self.draw_button(
            screen, self.settings_button, "CONFIGURACOES", NEON_PURPLE
        )

        self.draw_button(
            screen, self.exit_button, "SAIR", NEON_BLUE
        )

        controls = [
            "W A S D  ou  SETAS  |  MOVER",
            "ESC  |  PAUSAR DURANTE A PARTIDA"
        ]

        for index, control in enumerate(controls):

            text = self.font_controls.render(
                control, True, NEON_LILAC
            )

            screen.blit(
                text,
                text.get_rect(
                    center=(SCREEN_WIDTH // 2, 555 + index * 25)
                )
            )

        footer = self.font_label.render(
            "APERTE ENTER OU CLIQUE EM JOGAR",
            True,
            NEON_BLUE
        )

        screen.blit(
            footer,
            footer.get_rect(center=(SCREEN_WIDTH // 2, 620))
        )

    def draw(self, screen):

        screen.blit(self.background, (0, 0))

        self.draw_particles(screen)
        self.draw_panel(screen)

        self.draw_main(screen)

        pygame.display.flip()
