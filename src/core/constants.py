from random import choice
import pyglet
from PIL import Image


SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_TITLE = "Eternal Deep"
RANDOM_TITLES = [
    "Eternal Deep: Проект для Яндекс Лицея!",
    "Eternal Deep: Также попробуйте TBoI!",
    "Eternal Deep: Глубоко. Глубже. Ещё глубже...",
    "Вечные глубины: Также на русском языке!",
    "Eternal Deep: Здесь есть монстры!",
    "Eternal Deep: Жадность это грех!" 
]

def random_title():
    return choice(RANDOM_TITLES)


def load_pixel_cursor(path: str, scale: int = 3, hot_x: int = 0, hot_y_from_top: int = 0) -> pyglet.window.ImageMouseCursor:
    """Загрузка курсора"""
    pil_img = Image.open(path).convert("RGBA")
    new_size = (pil_img.width * scale, pil_img.height * scale)
    pil_img = pil_img.resize(new_size, Image.Resampling.NEAREST)

    raw_data = pil_img.tobytes()
    pyglet_img = pyglet.image.ImageData(
        pil_img.width,
        pil_img.height,
        "RGBA",
        raw_data,
        pitch=-pil_img.width * 4,
    )

    scaled_hot_x = hot_x * scale
    scaled_hot_y = pil_img.height - (hot_y_from_top * scale) - 1

    return pyglet.window.ImageMouseCursor(pyglet_img, hot_x=scaled_hot_x, hot_y=scaled_hot_y)