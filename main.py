
import pygame
import sys

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    FPS,
    GAME_TITLE,
    DARK_PURPLE,
    NEON_BLUE,
    NEON_LILAC,
    WHITE,
    MENU,
    PLAYING,
    PAUSED,
    GAME_OVER,
    VICTORY,
    VICTORY_SCORE,
    SETTINGS
)

from game.snake import Snake
from game.food import Food
from game.assets import load_background
from game.game_level import Level
from game.audio_manager import AudioManager
from screens.menu import Menu
from screens.setting import SettingsScreen
from screens.game_over import draw_game_over
from screens.victory import draw_victory


def draw_hud(screen, score, level):

    font = pygame.font.SysFont("Arial", 24, bold=True)

    score_text = font.render(
        f"SCORE: {score}", True, NEON_BLUE
    )

    level_text = font.render(
        f"LEVEL: {level.current_level}", True, WHITE
    )

    screen.blit(score_text, (20, 15))
    screen.blit(level_text, (850, 15))


def draw_message(screen, title, subtitle, color, controls=None):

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
        color,
        (panel.left + 36, panel.top + 4),
        (panel.right - 36, panel.top + 4),
        4
    )

    title_font = pygame.font.SysFont("Arial", 52, bold=True)
    subtitle_font = pygame.font.SysFont("Arial", 24, bold=True)
    controls_font = pygame.font.SysFont("Arial", 18)

    title_text = title_font.render(title, True, color)
    subtitle_text = subtitle_font.render(subtitle, True, WHITE)

    screen.blit(
        title_text,
        title_text.get_rect(
            center=(SCREEN_WIDTH // 2, panel.top + 86)
        )
    )

    screen.blit(
        subtitle_text,
        subtitle_text.get_rect(
            center=(SCREEN_WIDTH // 2, panel.top + 150)
        )
    )

    if controls:

        controls_text = controls_font.render(
            controls, True, NEON_LILAC
        )

        screen.blit(
            controls_text,
            controls_text.get_rect(
                center=(SCREEN_WIDTH // 2, panel.top + 216)
            )
        )


def reset_game():

    snake = Snake()
    level = Level()

    food = Food()

    food.spawn(
        snake.body,
        level.obstacles
    )

    score = 0

    return snake, food, level, score

def main():

    pygame.init()

    screen = pygame.display.set_mode(
        (SCREEN_WIDTH, SCREEN_HEIGHT)
    )

    background = load_background((SCREEN_WIDTH, SCREEN_HEIGHT))

    pygame.display.set_caption(GAME_TITLE)

    clock = pygame.time.Clock()

    menu = Menu()
    settings_screen = SettingsScreen()
    audio = AudioManager()
    state = MENU

    previous_state = None

    snake, food, level, score = reset_game()

    move_timer = 0

    running = True

    while running:

        delta_time = clock.tick(FPS)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if state == MENU:

                action = menu.handle_event(event)

                if action == "start":

                    snake, food, level, score = reset_game()

                    move_timer = 0
                    state = PLAYING

                elif action == "settings":

                    state = SETTINGS

                elif action == "quit":

                    running = False

            elif state == SETTINGS:

                action = settings_screen.handle_event(event, audio)

                if action == "back":
                    state = MENU

            elif state == PLAYING:

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_ESCAPE:

                        state = PAUSED

                    elif event.key in (
                        pygame.K_UP, pygame.K_w
                    ):
                        snake.change_direction((0, -1))

                    elif event.key in (
                        pygame.K_DOWN, pygame.K_s
                    ):
                        snake.change_direction((0, 1))

                    elif event.key in (
                        pygame.K_LEFT, pygame.K_a
                    ):
                        snake.change_direction((-1, 0))

                    elif event.key in (
                        pygame.K_RIGHT, pygame.K_d
                    ):
                        snake.change_direction((1, 0))

            elif state == PAUSED:

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_ESCAPE:
                        state = PLAYING

                    elif event.key == pygame.K_m:
                        state = MENU

            elif state in (GAME_OVER, VICTORY):

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_r:

                        snake, food, level, score = reset_game()

                        move_timer = 0
                        state = PLAYING

                    elif event.key == pygame.K_m:

                        state = MENU

                    elif event.key == pygame.K_ESCAPE:

                        running = False

        if state == PLAYING:

            move_timer += delta_time

            move_interval = 1000 / level.get_speed()

            if move_timer >= move_interval:

                snake.move()

                if not snake.alive:

                    state = GAME_OVER

                else:

                    if snake.body[0] in level.obstacles:

                        snake.alive = False
                        state = GAME_OVER

                    elif snake.body[0] == food.position:

                        if food.is_money_bag:
                            audio.play_effect("rare")
                        else:
                            audio.play_effect("money")

                        score += food.points

                        snake.grow()

                        level.update(score, snake.body)

                        if score >= VICTORY_SCORE:

                            state = VICTORY

                        else:

                            food.spawn(
                                snake.body,
                                level.obstacles
                            )

                move_timer = 0

        if state != previous_state:

            if state == MENU:

                audio.play_music("menu")

            elif state == PLAYING:

                if previous_state == PAUSED:
                    audio.resume_music()
                else:
                    audio.play_music("gameplay")

            elif state == PAUSED:

                audio.pause_music()

            elif state == GAME_OVER:

                audio.stop_music()
                audio.play_effect("game_over")

            elif state == VICTORY:

                audio.stop_music()
                audio.play_effect("victory")

            previous_state = state

        if state == MENU:

            menu.draw(screen)

        elif state == SETTINGS:

            settings_screen.draw(screen, audio)

        else:

            screen.blit(background, (0, 0))

            if state in (
                PLAYING, PAUSED, GAME_OVER, VICTORY
            ):

                level.draw(screen)
                food.draw(screen)
                snake.draw(screen)

                draw_hud(screen, score, level)

            if state == PAUSED:

                draw_message(
                    screen,
                    "PAUSADO",
                    "A partida esta pausada",
                    NEON_BLUE,
                    "ESC - CONTINUAR     M - MENU"
                )

            elif state == GAME_OVER:

                draw_game_over(
                    screen,
                    score,
                    level.current_level
                )

            elif state == VICTORY:

                draw_victory(
                    screen,
                    score,
                    level.current_level
                )

            pygame.display.flip()

    audio.stop_music()
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
