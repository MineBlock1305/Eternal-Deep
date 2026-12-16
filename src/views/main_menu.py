import arcade
import math
from src.core.constants import *


class MainMenu(arcade.View):
    def on_show_view(self):
        arcade.set_background_color(arcade.color.BLACK)
        self.time = 0.0
        self.all_sprites = arcade.SpriteList()

        self.cursor_default = load_pixel_cursor("assets/textures/gui/cursor_arrow.png", scale=3, hot_x=0, hot_y_from_top=0)
        self.cursor_hand = load_pixel_cursor("assets/textures/gui/cursor_hand.png", scale=3, hot_x=5, hot_y_from_top=0)
        self.window.set_mouse_cursor(self.cursor_default)

        logo_texture = arcade.load_texture("assets/textures/gui/logo.png")
        self.logo = arcade.Sprite(
            logo_texture,
            scale=5,
            center_x=SCREEN_WIDTH // 2,
            center_y=SCREEN_HEIGHT // 2 + min(250, 300),
        )
        self.all_sprites.append(self.logo)

        self.start_btn_normal = arcade.load_texture("assets/textures/gui/start_button.png", hit_box_algorithm=arcade.hitbox.algo_bounding_box)
        self.start_btn_hover = arcade.load_texture("assets/textures/gui/start_button_hover.png", hit_box_algorithm=arcade.hitbox.algo_bounding_box)

        self.start_button = arcade.Sprite(
            self.start_btn_normal,
            scale=5,
            center_x=SCREEN_WIDTH // 2,
            center_y=SCREEN_HEIGHT // 2 - min(100, 200),
        )
        self.start_btn_hovered = False
        self.all_sprites.append(self.start_button)

        self.background_texture = arcade.load_texture("assets/textures/gui/main_menu.png")

        self.menu_music = arcade.load_sound("assets/sounds/music/main_menu.mp3")
        self.music_player = self.menu_music.play(loop=True)

        self.hover_sound = arcade.load_sound("assets/sounds/gui/hover.mp3")

    def on_update(self, delta_time):
        self.time += delta_time
        self.logo.angle = 1 * math.sin(self.time * 1)

    def on_draw(self):
        """Отрисовка главного меню"""
        self.clear()
        arcade.draw_texture_rect(self.background_texture, arcade.rect.XYWH(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, SCREEN_WIDTH, SCREEN_HEIGHT))
        self.all_sprites.draw()


    def on_mouse_motion(self, x: float, y: float, dx: float, dy: float):
        if self.start_button.collides_with_point((x, y)):
            self.start_button.texture = self.start_btn_hover
            if self.start_btn_hovered == False:
                arcade.play_sound(self.hover_sound)
                self.window.set_mouse_cursor(self.cursor_hand)
            self.start_btn_hovered = True
        else:
            self.start_button.texture = self.start_btn_normal
            self.start_btn_hovered = False
            self.window.set_mouse_cursor(self.cursor_default)

    def on_mouse_press(self, x: float, y: float, button: int, modifiers: int):
        if button == arcade.MOUSE_BUTTON_LEFT and self.start_button.collides_with_point((x, y)):
            pass

    def on_key_press(self, key, modifiers):
        pass
