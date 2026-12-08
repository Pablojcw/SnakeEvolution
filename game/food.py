
import random

from settings import (
    SNAKE_SIZE,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    POINTS_PER_FOOD,
    POINTS_PER_MONEY_BAG,
    MONEY_BAG_CHANCE
)
from game.assets import load_sprite


class Food:

    def __init__(self):

        sprite_size = (SNAKE_SIZE + 6, SNAKE_SIZE + 6)
        self.money_image = load_sprite("money.png", sprite_size)
        self.money_bag_image = load_sprite(
            "saco_money.jpg",
            sprite_size,
            remove_white_background=True
        )

        self.position = (0, 0)
        self.points = POINTS_PER_FOOD
        self.is_money_bag = False
        self.spawn([])

    def spawn(self, snake_body, obstacles=None):

        if obstacles is None:
            obstacles = []

        max_x = SCREEN_WIDTH // SNAKE_SIZE
        max_y = SCREEN_HEIGHT // SNAKE_SIZE

        blocked_positions = set(snake_body) | set(obstacles)

        available_positions = [
            (x, y)
            for x in range(max_x)
            for y in range(max_y)
            if (x, y) not in blocked_positions
        ]

        if not available_positions:
            return False

        self.position = random.choice(available_positions)
        self.is_money_bag = random.random() < MONEY_BAG_CHANCE
        self.points = (
            POINTS_PER_MONEY_BAG
            if self.is_money_bag
            else POINTS_PER_FOOD
        )

        return True

    def draw(self, screen):

        x, y = self.position

        center = (
            x * SNAKE_SIZE + SNAKE_SIZE // 2,
            y * SNAKE_SIZE + SNAKE_SIZE // 2
        )

        image = (
            self.money_bag_image
            if self.is_money_bag
            else self.money_image
        )
        screen.blit(image, image.get_rect(center=center))
