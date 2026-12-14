import arcade

from game.views import StartView

WINDOW_WIDTH = 640
WINDOW_HEIGHT = 520
WINDOW_TITLE = "Ghostmine"


def main():
    window = arcade.Window(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
    window.show_view(StartView())
    arcade.run()


if __name__ == "__main__":
    main()
