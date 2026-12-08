
import pygame

from settings import (
    NEON_BLUE,
    SNAKE_SIZE,
    NEON_PURPLE,
    NEON_LILAC,
    DARK_PURPLE
)


class Level:

    def __init__(self):

        self.current_level = 1

        self.level_thresholds = {
            1: 0,
            2: 50,
            3: 100,
            4: 150,
            5: 200
        }

        self.speeds = {
            1: 8,
            2: 10,
            3: 12,
            4: 14,
            5: 16
        }

        def horizontal(y, start, end):
            return [
                (x, y)
                for x in range(start, end + 1)
            ]

        def vertical(x, start, end):
            return [
                (x, y)
                for y in range(start, end + 1)
            ]

        def merge(*groups):
            return list(dict.fromkeys(
                position
                for group in groups
                for position in group
            ))

        level_2 = merge(
            vertical(12, 5, 12),
            vertical(12, 18, 27),

            vertical(37, 7, 15),
            vertical(37, 21, 29),

            horizontal(8, 20, 29),
            horizontal(26, 20, 29)
        )

        level_3 = merge(
            level_2,

            horizontal(5, 3, 9),
            horizontal(5, 15, 22),

            horizontal(30, 28, 35),
            horizontal(30, 40, 47),

            vertical(5, 15, 23),
            vertical(44, 10, 18)
        )

        level_4 = merge(
            level_3,

            vertical(20, 2, 10),
            vertical(20, 15, 22),
            vertical(20, 27, 33),

            vertical(30, 3, 8),
            vertical(30, 14, 20),
            vertical(30, 26, 32),

            horizontal(17, 2, 10),
            horizontal(17, 39, 47)
        )

        level_5 = merge(
            level_4,

            horizontal(12, 3, 15),
            horizontal(12, 22, 34),
            horizontal(12, 40, 47),

            horizontal(22, 4, 13),
            horizontal(22, 19, 30),
            horizontal(22, 36, 46),

            vertical(15, 2, 7),
            vertical(15, 27, 33),

            vertical(34, 2, 7),
            vertical(34, 27, 33)
        )

        self.obstacles_by_level = {
            1: [],
            2: level_2,
            3: level_3,
            4: level_4,
            5: level_5
        }

        self.obstacles = []

    def update(self, score, snake_body=None):

        new_level = 1

        for level, threshold in self.level_thresholds.items():

            if score >= threshold:
                new_level = level

        if new_level == self.current_level:
            return False

        self.current_level = new_level

        new_obstacles = list(
            self.obstacles_by_level[self.current_level]
        )

        if snake_body is not None:

            occupied_positions = set(snake_body)

            new_obstacles = [
                obstacle
                for obstacle in new_obstacles
                if obstacle not in occupied_positions
            ]

        self.obstacles = new_obstacles

        return True

    def get_speed(self):

        return self.speeds[self.current_level]

    def draw(self, screen):

        for obstacle in self.obstacles:

            x, y = obstacle

            rect = pygame.Rect(
                x * SNAKE_SIZE + 2,
                y * SNAKE_SIZE + 2,
                SNAKE_SIZE - 4,
                SNAKE_SIZE - 4
            )

            glow_rect = rect.inflate(6, 6)

            pygame.draw.rect(
                screen,
                NEON_BLUE,
                glow_rect,
                border_radius=6
            )

            pygame.draw.rect(
                screen,
                NEON_BLUE,
                rect,
                border_radius=4
            )

            highlight = rect.inflate(-8, -8)

            pygame.draw.rect(
                screen,
                NEON_LILAC,
                highlight,
                border_radius=2
            )
