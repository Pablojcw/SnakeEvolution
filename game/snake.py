
import pygame

from settings import (
    SNAKE_SIZE,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    NEON_PURPLE,
    NEON_LILAC,
    DARK_PURPLE,
    NEON_PINK,
    NEON_BLUE,
    NEON_CYAN,
    YELLOW
)


class Snake:

    def __init__(self):

        center_x = (SCREEN_WIDTH // SNAKE_SIZE) // 2
        center_y = (SCREEN_HEIGHT // SNAKE_SIZE) // 2

        self.body = [
            (center_x, center_y),
            (center_x - 1, center_y),
            (center_x - 2, center_y)
        ]

        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.grow_pending = False
        self.alive = True

    def change_direction(self, new_direction):

        opposite = (-self.direction[0], -self.direction[1])

        if new_direction != opposite:
            self.next_direction = new_direction

    def move(self):

        self.direction = self.next_direction

        head_x, head_y = self.body[0]
        dx, dy = self.direction

        new_head = (head_x + dx, head_y + dy)

        max_x = SCREEN_WIDTH // SNAKE_SIZE
        max_y = SCREEN_HEIGHT // SNAKE_SIZE

        if (
            new_head[0] < 0 or new_head[0] >= max_x or
            new_head[1] < 0 or new_head[1] >= max_y
        ):
            self.alive = False
            return

        body_to_check = self.body if self.grow_pending else self.body[:-1]

        if new_head in body_to_check:
            self.alive = False
            return

        self.body.insert(0, new_head)

        if self.grow_pending:
            self.grow_pending = False
        else:
            self.body.pop()

    def grow(self):
        self.grow_pending = True

    def draw(self, screen):

        points = [
            (
                x * SNAKE_SIZE + SNAKE_SIZE // 2,
                y * SNAKE_SIZE + SNAKE_SIZE // 2
            )
            for x, y in self.body
        ]

        if not points:
            return

        body_colors = (
            NEON_PINK,
            NEON_PURPLE,
            NEON_BLUE,
            NEON_CYAN,
            NEON_LILAC,
            YELLOW
        )

        for index in range(len(points) - 1, 0, -1):

            start = points[index]
            end = points[index - 1]
            color = body_colors[(index - 1) % len(body_colors)]

            pygame.draw.line(
                screen,
                DARK_PURPLE,
                start,
                end,
                20
            )
            pygame.draw.line(
                screen,
                color,
                start,
                end,
                15
            )

            for point in (start, end):
                pygame.draw.circle(screen, DARK_PURPLE, point, 10)
                pygame.draw.circle(screen, color, point, 7)

        head_x, head_y = points[0]

        head_rect = pygame.Rect(
            head_x - 10,
            head_y - 9,
            20,
            18
        )

        pygame.draw.ellipse(
            screen,
            DARK_PURPLE,
            head_rect.inflate(6, 6)
        )

        pygame.draw.ellipse(
            screen,
            NEON_CYAN,
            head_rect
        )

        pygame.draw.ellipse(
            screen,
            NEON_BLUE,
            head_rect.inflate(-6, -5)
        )

        dx, dy = self.direction

        perpendicular = (-dy, dx)

        eye_distance = 4
        eye_forward = 3

        for side in (-1, 1):

            eye_x = (
                head_x +
                dx * eye_forward +
                perpendicular[0] * eye_distance * side
            )

            eye_y = (
                head_y +
                dy * eye_forward +
                perpendicular[1] * eye_distance * side
            )

            pygame.draw.circle(
                screen,
                (255, 255, 255),
                (eye_x, eye_y),
                2
            )
