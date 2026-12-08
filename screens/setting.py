import pygame

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BACKGROUND,
    DARK_PURPLE,
    NEON_BLUE,
    NEON_LILAC,
    NEON_PINK,
    NEON_PURPLE,
    WHITE
)
from game.assets import load_background


class SettingsScreen:

    def __init__(self):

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

        self.title_font = pygame.font.SysFont(
            "Arial", 50, bold=True
        )
        self.label_font = pygame.font.SysFont(
            "Arial", 22, bold=True
        )
        self.button_font = pygame.font.SysFont(
            "Arial", 22, bold=True
        )
        self.hint_font = pygame.font.SysFont(
            "Arial", 16
        )

        self.music_slider = pygame.Rect(
            SCREEN_WIDTH // 2 - 150, 275, 300, 8
        )
        self.effects_slider = pygame.Rect(
            SCREEN_WIDTH // 2 - 150, 375, 300, 8
        )
        self.mute_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 120, 430, 240, 48
        )
        self.back_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 120, 510, 240, 48
        )
        self.dragging_slider = None

    @staticmethod
    def _slider_value(slider, mouse_x):

        value = (mouse_x - slider.left) / slider.width
        return max(0.0, min(1.0, value))

    def handle_event(self, event, audio):

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.dragging_slider = None
            return "back"

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if self.back_button.collidepoint(event.pos):
                self.dragging_slider = None
                return "back"

            if self.mute_button.collidepoint(event.pos):
                audio.toggle_mute()
                return None

            if self.music_slider.inflate(0, 24).collidepoint(event.pos):
                self.dragging_slider = "music"
                audio.set_music_volume(
                    self._slider_value(self.music_slider, event.pos[0])
                )

            elif self.effects_slider.inflate(0, 24).collidepoint(event.pos):
                self.dragging_slider = "effects"
                audio.set_effects_volume(
                    self._slider_value(self.effects_slider, event.pos[0])
                )

        elif event.type == pygame.MOUSEMOTION:

            if self.dragging_slider == "music":
                audio.set_music_volume(
                    self._slider_value(self.music_slider, event.pos[0])
                )

            elif self.dragging_slider == "effects":
                audio.set_effects_volume(
                    self._slider_value(self.effects_slider, event.pos[0])
                )

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging_slider = None

        return None

    def _draw_button(self, screen, rect, text, color):

        hover = rect.collidepoint(pygame.mouse.get_pos())
        fill = color if hover else (25, 15, 38)

        pygame.draw.rect(
            screen, fill, rect, border_radius=12
        )
        pygame.draw.rect(
            screen, color, rect, width=2, border_radius=12
        )

        label = self.button_font.render(
            text, True, BACKGROUND if hover else color
        )
        screen.blit(label, label.get_rect(center=rect.center))

    def _draw_slider(self, screen, slider, label, volume):

        label_surface = self.label_font.render(
            label, True, WHITE
        )
        screen.blit(
            label_surface,
            label_surface.get_rect(
                center=(SCREEN_WIDTH // 2, slider.top - 45)
            )
        )

        pygame.draw.rect(
            screen,
            (45, 30, 65),
            slider.inflate(0, 8),
            border_radius=8
        )

        filled_width = int(slider.width * volume)
        if filled_width:
            pygame.draw.rect(
                screen,
                NEON_PURPLE,
                pygame.Rect(
                    slider.left,
                    slider.top,
                    filled_width,
                    slider.height
                ),
                border_radius=8
            )

        knob = (slider.left + filled_width, slider.centery)
        pygame.draw.circle(screen, DARK_PURPLE, knob, 12)
        pygame.draw.circle(screen, NEON_LILAC, knob, 8)

        percentage = self.hint_font.render(
            f"{int(volume * 100)}%", True, NEON_LILAC
        )
        screen.blit(
            percentage,
            percentage.get_rect(
                center=(SCREEN_WIDTH // 2, slider.bottom + 25)
            )
        )

    def draw(self, screen, audio):

        screen.blit(self.background, (0, 0))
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

        title = self.title_font.render(
            "CONFIGURACOES", True, NEON_LILAC
        )
        screen.blit(
            title,
            title.get_rect(center=(SCREEN_WIDTH // 2, 155))
        )

        self._draw_slider(
            screen, self.music_slider, "VOLUME DA MUSICA",
            audio.music_volume
        )
        self._draw_slider(
            screen, self.effects_slider, "EFEITOS SONOROS",
            audio.effects_volume
        )

        mute_text = (
            "ATIVAR AUDIO" if audio.muted
            else "SILENCIAR AUDIO"
        )
        self._draw_button(
            screen, self.mute_button, mute_text, NEON_PINK
        )
        self._draw_button(
            screen, self.back_button, "VOLTAR", NEON_BLUE
        )

        hint = self.hint_font.render(
            "ARRASTE OS CONTROLES PARA AJUSTAR O VOLUME",
            True,
            NEON_LILAC
        )
        screen.blit(
            hint,
            hint.get_rect(center=(SCREEN_WIDTH // 2, 590))
        )

        pygame.display.flip()