import arcade

from game.map import COLS, ROWS
from game.views import StartView, TILE_SIZE


if __name__ == "__main__":
    window = arcade.Window(COLS * TILE_SIZE, ROWS * TILE_SIZE, "Ghostmine")
    window.show_view(StartView())
    arcade.run()
