import arcade
import math
from src.core.constants import *
from src.views.game import MainGame
from pyglet.graphics import Batch


class MainMenu(arcade.View):
    def on_show_view(self):
        arcade.set_background_color(arcade.color.BLACK)
        self.time = 0.0
        self.all_sprites = arcade.SpriteList()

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

        self.text_batch = Batch()

        self.version_text = arcade.Text(
            "v0.1 DEV",
            x=SCREEN_WIDTH - 100,
            y=SCREEN_HEIGHT // 2 + 150,
            color=arcade.color.WHITE,
            font_size=16,
            font_name="CHAOS16",
            anchor_x="right",
            anchor_y="bottom",
            batch=self.text_batch
        )

        self.disclaimer_text = arcade.Text(
            "Дисклеймер: некоторые ассеты ВЗАИМСТВОВАНЫ, и будут заменены оригинальными после окончания разработки",
            x=SCREEN_WIDTH // 2,
            y=SCREEN_HEIGHT // 2 + 70,
            color=arcade.color.WHITE,
            font_size=16,
            font_name="CHAOS16",
            anchor_x="center",
            anchor_y="center",
            batch=self.text_batch
        )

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
        self.text_batch.draw()

    def on_mouse_motion(self, x: float, y: float, dx: float, dy: float):
        if self.start_button.collides_with_point((x, y)):
            self.start_button.texture = self.start_btn_hover
            if self.start_btn_hovered == False:
                arcade.play_sound(self.hover_sound)
            self.start_btn_hovered = True
        else:
            self.start_button.texture = self.start_btn_normal
            self.start_btn_hovered = False

    def on_mouse_press(self, x: float, y: float, button: int, modifiers: int):
        if button == arcade.MOUSE_BUTTON_LEFT and self.start_button.collides_with_point((x, y)):
            self.start_game()

    def start_game(self):
        """Начинает игру"""
        game_view = MainGame()
        self.window.show_view(game_view)