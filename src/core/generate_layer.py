import random
import hashlib
from src.core.constants import *
from src.core.blocks import BlockSprite, BLOCK_REGISTRY

def string_to_seed(strseed: str) -> int:
    """Преобразует строку в числовой сид"""
    return int(hashlib.sha256(strseed.encode('utf-8')).hexdigest(), 16)

def generate_seed(ln: int = 8) -> int:
    """Генерирует случайный сид из случайных символов"""
    seed = ''.join(random.choices(RANDOM_SEED, k=ln))
    return string_to_seed(seed)

def generate_layer(layer_type: int, width: int, height: int, seed: int | None = None, block_chance: float = 0.65, smooth: int = 4) -> list[list[int]]:
    """Генерирует слой (уровень)"""
    if seed is None:
        seed = generate_seed(8)
        
    rng = random.Random(seed)
    layer = [[1 if rng.random() < block_chance else 0 for _ in range(width)] for _ in range(height)]

    for _ in range(smooth):
        new_layer = [row[:] for row in layer]
        for y in range(height):
            for x in range(width):
                walls = count_nearby(layer, x, y, width, height)
                new_layer[y][x] = 1 if walls >= 5 else 0
        layer = new_layer

    block_type = choose_block_type(layer_type)

    return [[block_type if layer[y][x] == 1 else 0 for x in range(width)] for y in range(height)]

def count_nearby(layer, cx, cy, w, h) -> int:
    """Считает соседей клетки при генерации слоя"""
    count = 0
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < w and 0 <= ny < h:
                count += layer[ny][nx]
            else:
                count += 1
    return count

def create_map_sprites(self, extra_wall_height: int = 10):
    """Создаёт спрайты для всех блоков"""
    height = len(self.layer)
    width = len(self.layer[0])

    for y in range(height):
        for x in range(width):
            block_id = self.layer[y][x]
            block_data = BLOCK_REGISTRY.get(block_id)
            
            if block_data and block_data.id != 0:
                sprite = BlockSprite(
                    block_type=block_data,
                    center_x=x * TILE_SIZE + TILE_SIZE // 2,
                    center_y=y * TILE_SIZE + TILE_SIZE // 2,
                    scale=TILE_SIZE // block_data.texture.width
                )
                self.block_sprites.append(sprite)

    bedrock_data = BLOCK_REGISTRY.get(3)
    if bedrock_data:
        for y in range(height + extra_wall_height):
            for x in (-1, width):
                sprite = BlockSprite(
                    block_type=bedrock_data,
                    center_x=x * TILE_SIZE + TILE_SIZE // 2,
                    center_y=y * TILE_SIZE + TILE_SIZE // 2,
                    scale=TILE_SIZE // bedrock_data.texture.width
                )
                self.block_sprites.append(sprite)

def choose_block_type(layer: int) -> int:
    """Выбирает какой тип блока будет использован на слое"""
    if layer == 1:
        return 1
    elif layer == 2:
        return 2
    else:
        return 1