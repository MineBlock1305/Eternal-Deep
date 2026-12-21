from random import choice
import arcade

# Ассеты
arcade.load_font("assets/fonts/CHAOS16.otf")

# Игра
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_TITLE = "Eternal Deep"
RANDOM_TITLES = [
    "Eternal Deep: Проект для Яндекс Лицея!",
    "Eternal Deep: Также попробуйте The Binding of Isaac!",
    "Eternal Deep: Глубоко. Глубже. Ещё глубже...",
    "Вечные глубины: Полностью на русском языке!",
    "Eternal Deep: Здесь есть монстры!",
    "Eternal Deep: Жадность это грех!",
    "Eternal Deep: Жалость? Пф-ф-ф, не слышали!",
    "Eternal Deep: Spelunky нервно курит в сторонке",
    "Eternal Deep: Первое правило - не копай под себя",
    "!адокбйав %0 :peeD lanretE",
    "Eternal Deep: Смерть - не конец существования",
    "3tern@l D3ep: [[СИЛА NE0]]"
]

def random_title() -> str:
    """Как очевидно из названия, выбор случайного заголовка"""
    return choice(RANDOM_TITLES)

def load_texture_pair(filename: str) -> list[arcade.Texture, arcade.Texture]:
    """Загружает обычную и отзеркаленную текстуры"""
    texture = arcade.load_texture(filename)
    return [
        texture,
        texture.flip_left_right(),
    ]


# Генерация
RANDOM_SEED = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
LAYER_SIZE = 64
TILE_SIZE = 64


# Игрок
PLAYER_BASE_HP = 6
PLAYER_BASE_SPEED = 3.5
PLAYER_BASE_DAMAGE = 2.0
PLAYER_BASE_ATTACK_SPEED = 1.5
PLAYER_BASE_RANGE = 1.5 * TILE_SIZE
PLAYER_BASE_MAX_JUMPS = 1
PLAYER_BASE_JUMP_STRENGHT = 12

PLAYER_ACCELERATION = 0.7
PLAYER_FRICTION = 0.9

PLAYER_IDLE_ANIMATION_FPS = 20
PLAYER_WALK_ANIMATION_FPS = 5
PLAYER_JUMP_ANIMATION_FPS = 10
PLAYER_FALL_ANIMATION_FPS = 10
PLAYER_RIGHT_FACING = 0
PLAYER_LEFT_FACING = 1

COYOTE_TIME = 0.08
JUMP_BUFFER = 0.12

CAMERA_LERP = 0.12