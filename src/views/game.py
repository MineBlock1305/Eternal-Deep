import arcade
from src.core.constants import *
from src.core.generate_layer import generate_layer, create_map_sprites
from src.core.blocks import raycast_block
import math

class MainGame(arcade.View):
    def on_show_view(self):
        arcade.set_background_color(arcade.color.BLACK)
        
        # Списки спрайтов
        self.back_sprites = arcade.SpriteList()
        self.block_sprites = arcade.SpriteList(use_spatial_hash=True)
        self.player_sprites = arcade.SpriteList()

        # Камеры
        self.world_camera = arcade.camera.Camera2D()
        self.gui_camera = arcade.camera.Camera2D()

        # Загрузка текстур
        self.pickaxe_texture = arcade.load_texture("assets/textures/item/pickaxe.png")

        player_main_path = "assets/textures/entity/player"
        self.player_idle_textures = []
        for i in range(2):
            texture = load_texture_pair(f"{player_main_path}/idle/{i}.png")
            self.player_idle_textures.append(texture)
        self.player_walk_textures = []
        for i in range(8):
            texture = load_texture_pair(f"{player_main_path}/walk/{i}.png")
            self.player_walk_textures.append(texture)

        self.player_jump_textures = []
        for i in range(2):
            texture = load_texture_pair(f"{player_main_path}/jump/{i}.png")
            self.player_jump_textures.append(texture)

        self.player_fall_textures = []
        for i in range(2):
            texture = load_texture_pair(f"{player_main_path}/fall/{i}.png")
            self.player_fall_textures.append(texture)

        # Характеристики игрока в забеге
        self.player_speed = PLAYER_BASE_SPEED
        self.player_hp = PLAYER_BASE_HP
        self.player_attack_speed = PLAYER_BASE_ATTACK_SPEED
        self.player_damage = PLAYER_BASE_DAMAGE
        self.player_range = PLAYER_BASE_RANGE
        self.max_jumps = PLAYER_BASE_MAX_JUMPS
        self.jump_strenght = PLAYER_BASE_JUMP_STRENGHT

        # Текстура (анимация) игрока
        self.cur_texture = 0
        self.character_face_direction = PLAYER_RIGHT_FACING

        # Управление игрока
        self.up_pressed = False
        self.left_pressed = False
        self.right_pressed = False
        self.jump_buffer_timer = 0.0
        self.time_since_ground = 999.0
        self.jumps_left = PLAYER_BASE_MAX_JUMPS

        self.setup()

    def setup(self):
        self.window.set_caption(random_title())

        # Генерация слоя
        self.layer_type = 1
        self.layer = generate_layer(self.layer_type, LAYER_SIZE, LAYER_SIZE)
        create_map_sprites(self)

        # Игрок
        self.player = arcade.Sprite(self.player_idle_textures[0][self.character_face_direction], 1.75, LAYER_SIZE // 2 * TILE_SIZE, (LAYER_SIZE + 1) * TILE_SIZE)
        self.player.hit_box = arcade.hitbox.HitBox([(-16, -28), (16, -28), (16, 28), (-16, 28)])
        self.player_sprites.append(self.player)

        # Кирка
        self.pickaxe_sprite = arcade.Sprite(self.pickaxe_texture, 2)
        self.pickaxe_orbit = 35
        self.pickaxe_angle = 45
        self.player_sprites.append(self.pickaxe_sprite)

        self.physics_engine = arcade.PhysicsEnginePlatformer(player_sprite=self.player, walls=self.block_sprites, gravity_constant=0.8)

    def on_update(self, delta_time: float):
        # Движение игрока
        target_speed_x = 0
        if self.left_pressed:
            target_speed_x -= self.player_speed
        if self.right_pressed:
            target_speed_x += self.player_speed
        
        if target_speed_x != 0:
            self.player.change_x += (target_speed_x - self.player.change_x) * PLAYER_ACCELERATION
        else:
            self.player.change_x *= PLAYER_FRICTION
            if abs(self.player.change_x) < 0.1:
                self.player.change_x = 0

        # Прыжок
        grounded = self.physics_engine.can_jump()
        if grounded:
            self.time_since_ground = 0.0
            self.jumps_left = self.max_jumps
        else:
            self.time_since_ground += delta_time
            if self.time_since_ground > COYOTE_TIME and self.jumps_left == self.max_jumps:
                self.jumps_left -= 1

        if self.jump_buffer_timer > 0:
            self.jump_buffer_timer -= delta_time

        want_jump = self.up_pressed or (self.jump_buffer_timer > 0)
        can_coyote = (self.time_since_ground <= COYOTE_TIME)

        if want_jump and (grounded or can_coyote or self.jumps_left > 0):
            if self.jumps_left > 0:
                self.player.change_y = self.jump_strenght
                self.jumps_left -= 1
                self.time_since_ground = COYOTE_TIME + 1.0
                self.jump_buffer_timer = 0.0
                self.up_pressed = False

        self.physics_engine.update()

        # Угол и позиция кирки
        anchor_x = self.player.center_x
        anchor_y = self.player.center_y - 10

        mouse_pos = (self.window.mouse["x"], self.window.mouse["y"])
        world_mouse_pos = self.world_camera.unproject(mouse_pos)

        dx = world_mouse_pos[0] - anchor_x
        dy = world_mouse_pos[1] - anchor_y
        dist = math.hypot(dx, dy)

        if dist > 0:
            self.pickaxe_sprite.center_x = anchor_x + (dx / dist) * self.pickaxe_orbit
            self.pickaxe_sprite.center_y = anchor_y + (dy / dist) * self.pickaxe_orbit

        self.pickaxe_angle = arcade.math.get_angle_degrees(anchor_x, anchor_y, world_mouse_pos[0], world_mouse_pos[1])

        self.pickaxe_sprite.angle = self.pickaxe_angle + 45

        # Анимация игрока
        if world_mouse_pos[0] < self.player.center_x:
            self.character_face_direction = PLAYER_LEFT_FACING
        else:
            self.character_face_direction = PLAYER_RIGHT_FACING

        self.update_animation()

        # Камера
        target = (self.player.center_x, self.player.center_y)
        cx, cy = self.world_camera.position
        smooth = (cx + (target[0] - cx) * CAMERA_LERP,
                  cy + (target[1] - cy) * CAMERA_LERP)

        half_w = self.world_camera.viewport_width / 2
        half_h = self.world_camera.viewport_height / 2
        cam_x = max(half_w, min(LAYER_SIZE * TILE_SIZE - half_w, smooth[0]))
        cam_y = max(half_h, min(LAYER_SIZE * TILE_SIZE + 4 * TILE_SIZE - half_h, smooth[1]))

        self.world_camera.position = (cam_x, cam_y)

    def on_draw(self):
        self.clear()

        self.world_camera.use()
        self.back_sprites.draw()
        self.block_sprites.draw()
        self.player_sprites.draw()

    def on_key_press(self, key: int, modifiers: int):
        if key in (arcade.key.W, arcade.key.UP, arcade.key.SPACE):
            self.up_pressed = True
            self.jump_buffer_timer = JUMP_BUFFER
        elif key in (arcade.key.A, arcade.key.LEFT):
            self.left_pressed = True
        elif key in (arcade.key.D, arcade.key.RIGHT):
            self.right_pressed = True

    def on_key_release(self, key: int, modifiers: int):
        if key in (arcade.key.W, arcade.key.UP, arcade.key.SPACE):
            self.up_pressed = False
        elif key in (arcade.key.A, arcade.key.LEFT):
            self.left_pressed = False
        elif key in (arcade.key.D, arcade.key.RIGHT):
            self.right_pressed = False

    def on_mouse_press(self, x: int, y: int, button: int, modifiers: int):
        if button == arcade.MOUSE_BUTTON_LEFT:
            anchor_x = self.player.center_x
            anchor_y = self.player.center_y - 10
            world_mouse_pos = self.world_camera.unproject((x, y))
            
            target_block = raycast_block(self, start_x=anchor_x, start_y=anchor_y, target_x=world_mouse_pos[0], target_y=world_mouse_pos[1],  max_dist=self.player_range, step=4.0)
            
            if target_block:
                is_broken = target_block.take_damage(1)
                if is_broken:
                    grid_x = int(target_block.center_x // TILE_SIZE)
                    grid_y = int(target_block.center_y // TILE_SIZE)
                    self.layer[grid_y][grid_x] = 0

    def update_animation(self):
        """Обновляет анимацию игрока"""
        direction = self.character_face_direction

        # print(self.player.change_x, self.player.change_y) ОТЛАДОЧНЫЙ КОД

        # Анимация стояния
        if abs(self.player.change_x) <= 0.5 and abs(self.player.change_y) <= 0.5:
            self.cur_texture += 1
            if self.cur_texture >= len(self.player_idle_textures) * PLAYER_IDLE_ANIMATION_FPS:
                self.cur_texture = 0
            frame = self.cur_texture // PLAYER_IDLE_ANIMATION_FPS
            self.player.texture = self.player_idle_textures[frame][direction]
            return

        # Анимация ходьбы
        if abs(self.player.change_x) >= 0.5 and self.player.change_y == 0:
            self.cur_texture += 1
            if self.cur_texture >= len(self.player_walk_textures) * PLAYER_WALK_ANIMATION_FPS:
                self.cur_texture = 0
            frame = self.cur_texture // PLAYER_WALK_ANIMATION_FPS
            self.player.texture = self.player_walk_textures[frame][direction]
            return

        # Анимация прыжка
        if self.player.change_y >= 0.1:
            self.cur_texture += 1
            if self.cur_texture >= len(self.player_jump_textures) * PLAYER_JUMP_ANIMATION_FPS:
                self.cur_texture = 0
            frame = self.cur_texture // PLAYER_JUMP_ANIMATION_FPS
            self.player.texture = self.player_jump_textures[frame][direction]
            return

        # Анимация падения
        if self.player.change_y <= -0.75:
            self.cur_texture += 1
            if self.cur_texture >= len(self.player_fall_textures) * PLAYER_FALL_ANIMATION_FPS:
                self.cur_texture = 0
            frame = self.cur_texture // PLAYER_FALL_ANIMATION_FPS
            self.player.texture = self.player_fall_textures[frame][direction]
            return
