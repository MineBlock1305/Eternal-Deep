import arcade
from src.views.main_menu import *
from src.core.constants import *


arcade.SpriteList.DEFAULT_TEXTURE_FILTER = (arcade.gl.NEAREST, arcade.gl.NEAREST)


def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, random_title())
    start_view = MainMenu()
    window.show_view(start_view)
    arcade.run()


if __name__ == "__main__":
    main()