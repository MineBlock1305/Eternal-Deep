from dataclasses import dataclass, field
from typing import Optional
import arcade
import math


@dataclass
class BlockType:
    """Свойства блока"""
    id: int
    name: str
    hp: int
    texture: arcade.Texture


class BlockSprite(arcade.Sprite):
    """Спрайт блока"""
    def __init__(self, block_type: BlockType, center_x: float, center_y: float, scale: float):
        super().__init__(
            block_type.texture,
            scale=scale,
            center_x=center_x,
            center_y=center_y,
        )
        self.block_type = block_type
        self.current_hp = block_type.hp

    def take_damage(self, damage: int) -> bool:
        """Ломание блока. Возвращает True, если сломан"""
        self.current_hp -= damage
        if self.current_hp == 0:
            self.remove_from_sprite_lists()
            return True
        return False


BLOCK_REGISTRY = {
    0: BlockType(id=0, name="air", hp=0, texture=arcade.load_texture("assets/textures/block/back.png")),
    1: BlockType(id=1, name="stone", hp=1, texture=arcade.load_texture("assets/textures/block/stone.png")),
    2: BlockType(id=2, name="deepslate", hp=2, texture=arcade.load_texture("assets/textures/block/deepslate.png")),
    3: BlockType(id=3, name="bedrock", hp=-1, texture=arcade.load_texture("assets/textures/block/back.png")),
}


def raycast_block(self, start_x: float, start_y: float, target_x: float, target_y: float, max_dist: float, step: float = 4.0):
    """Рейкаст для блоков"""
    dx = target_x - start_x
    dy = target_y - start_y
    dist = math.hypot(dx, dy)
    if dist == 0:
        return None
    
    step_x = (dx / dist) * step
    step_y = (dy / dist) * step
    actual_dist = min(dist, max_dist)
    steps = int(actual_dist // step)
    curr_x, curr_y = start_x, start_y

    for _ in range(steps):
        curr_x += step_x
        curr_y += step_y
        hit_blocks = arcade.get_sprites_at_point((curr_x, curr_y), self.block_sprites)
        if hit_blocks:
            return hit_blocks[0]
        
    return None