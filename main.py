import arcade
from src.views.main_menu import *
from src.core.constants import *


arcade.SpriteList.DEFAULT_TEXTURE_FILTER = (arcade.gl.NEAREST, arcade.gl.NEAREST)


class MainGame(arcade.View):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.ASH_GREY)

    def setup(self):
        pass

    def on_update(self, delta_time):
        pass

    def on_draw(self):
        self.clear()


    def on_key_press(self, key, modifiers):
        pass


def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, random_title())
    start_view = MainMenu()
    window.show_view(start_view)
    arcade.run()


if __name__ == "__main__":
    main()
