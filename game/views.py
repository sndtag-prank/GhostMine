import arcade

from .map import GameMap
from .player import Player

TILE_SIZE = 40
ENTER_KEYS = (arcade.key.ENTER, arcade.key.NUM_ENTER)
KEY_TO_DIRECTION = {
    arcade.key.W: "up",
    arcade.key.UP: "up",
    arcade.key.S: "down",
    arcade.key.DOWN: "down",
    arcade.key.A: "left",
    arcade.key.LEFT: "left",
    arcade.key.D: "right",
    arcade.key.RIGHT: "right",
}


class StartView(arcade.View):
    def on_draw(self):
        self.clear()
        arcade.draw_text(
            "GHOSTMINE",
            self.window.width / 2, 340,
            arcade.color.WHITE, 42,
            anchor_x="center", anchor_y="center", bold=True,
        )
        arcade.draw_text(
            "Enter - start",
            self.window.width / 2, 240,
            arcade.color.LIGHT_GRAY, 18,
            anchor_x="center", anchor_y="center",
        )

    def on_key_press(self, key, modifiers):
        if key in ENTER_KEYS:
            self.window.show_view(GameView())


class GameView(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map = GameMap()
        self.player = Player(*self.game_map.start_pos)

    def on_draw(self):
        self.clear()
        px = self.player.x * TILE_SIZE + TILE_SIZE / 2
        py = self.player.y * TILE_SIZE + TILE_SIZE / 2
        arcade.draw_circle_filled(px, py, TILE_SIZE * 0.3, arcade.color.YELLOW)

    def on_key_press(self, key, modifiers):
        direction = KEY_TO_DIRECTION.get(key)
        if direction is not None:
            self.player.press(direction)

    def on_key_release(self, key, modifiers):
        direction = KEY_TO_DIRECTION.get(key)
        if direction is not None:
            self.player.release(direction)

    def on_update(self, delta_time):
        self.player.update(delta_time, self.game_map)