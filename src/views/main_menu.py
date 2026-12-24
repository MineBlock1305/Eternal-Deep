import arcade
import math
from src.core.constants import *
from src.views.game import MainGame
from pyglet.graphics import Batch
from arcade.gui import UIManager, UITextureButton, UILabel
from arcade.gui.widgets.layout import UIAnchorLayout, UIBoxLayout

class MainMenu(arcade.View):
    def on_show_view(self):
        arcade.set_background_color(arcade.color.BLACK)
        self.time = 0.0
        self.all_sprites = arcade.SpriteList()

        self.manager = UIManager()
        self.manager.enable()

        self.disclaimer_anchor = UIAnchorLayout(x=SCREEN_WIDTH // 2,
                                                y=SCREEN_HEIGHT // 2 + 70,
                                                size_hint=None)
        self.version_anchor = UIAnchorLayout(x=SCREEN_WIDTH - 100,
                                             y=SCREEN_HEIGHT // 2 + 150,
                                             size_hint=None)

        self.buttons_anchor = UIAnchorLayout(x=SCREEN_WIDTH // 2,
                                             y=SCREEN_HEIGHT // 2 - 100,
                                            size_hint=None)
        self.buttons_layout = UIBoxLayout(vertical=False, space_between=10)

        self.setup_widgets()
        self.manager.add(self.disclaimer_anchor)
        self.manager.add(self.version_anchor)
        self.buttons_anchor.add(self.buttons_layout)
        self.manager.add(self.buttons_anchor)

        logo_texture = arcade.load_texture("assets/textures/gui/logo.png")
        self.logo = arcade.Sprite(
            logo_texture,
            scale=5,
            center_x=SCREEN_WIDTH // 2,
            center_y=SCREEN_HEIGHT // 2 + min(250, 300),
        )
        self.all_sprites.append(self.logo)

        self.start_btn_hovered = False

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
        self.manager.draw(pixelated=True)

    def start_game(self):
        """Начинает игру"""
        game_view = MainGame()
        self.window.show_view(game_view)

    def setup_widgets(self):
        disclaimer_label = UILabel(text="Дисклеймер: некоторые ассеты ВЗАИМСТВОВАНЫ, и будут заменены оригинальными после окончания разработки",
                                   font_size=16,
                                   font_name="CHAOS16",
                                   text_color=arcade.color.WHITE,
                                   width=300,
                                   align="center")
        self.disclaimer_anchor.add(disclaimer_label)

        version_label = UILabel(text="v0.1 DEV",
                                font_size=16,
                                font_name="CHAOS16",
                                text_color=arcade.color.WHITE,
                                width=300,
                                align="center")
        self.version_anchor.add(version_label)

        start_btn_normal = arcade.load_texture("assets/textures/gui/start_button.png", hit_box_algorithm=arcade.hitbox.algo_bounding_box)
        start_btn_hover = arcade.load_texture("assets/textures/gui/start_button_hover.png", hit_box_algorithm=arcade.hitbox.algo_bounding_box)
        start_btn = UITextureButton(texture=start_btn_normal,
                                 texture_hovered=start_btn_hover,
                                 scale=5.0)
        start_btn.on_click = lambda event: self.start_game()
        self.buttons_layout.add(start_btn)
