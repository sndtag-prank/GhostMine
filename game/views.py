import arcade

ENTER_KEYS = (arcade.key.ENTER, arcade.key.NUM_ENTER)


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
    def on_draw(self):
        self.clear()
