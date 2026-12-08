from functools import lru_cache
from pathlib import Path

import pygame


IMAGE_DIRECTORY = Path(__file__).resolve().parent.parent / "assests" / "image"


@lru_cache(maxsize=8)
def load_sprite(filename, size, remove_white_background=False):

    image_path = IMAGE_DIRECTORY / filename
    image = pygame.image.load(str(image_path)).convert_alpha()

    if remove_white_background:
        background_mask = pygame.mask.from_threshold(
            image,
            (255, 255, 255),
            (40, 40, 40, 255)
        )
        mask_surface = background_mask.to_surface(
            setcolor=(255, 255, 255, 0),
            unsetcolor=(255, 255, 255, 255)
        )
        image.blit(
            mask_surface,
            (0, 0),
            special_flags=pygame.BLEND_RGBA_MULT
        )

    return pygame.transform.smoothscale(image, size)


@lru_cache(maxsize=4)
def load_background(size):

    image_path = IMAGE_DIRECTORY / "fundo.png"
    image = pygame.image.load(str(image_path)).convert()

    scale = max(
        size[0] / image.get_width(),
        size[1] / image.get_height()
    )
    scaled_size = (
        round(image.get_width() * scale),
        round(image.get_height() * scale)
    )
    image = pygame.transform.smoothscale(image, scaled_size)

    left = (image.get_width() - size[0]) // 2
    top = (image.get_height() - size[1]) // 2
    crop = pygame.Rect(left, top, size[0], size[1])

    return image.subsurface(crop).copy()
