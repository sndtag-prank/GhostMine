import arcade

CELL = 40
MAP = [
    "...............",
    "..##......#....",
    "..#...X...#....",
    "..#........X...",
    ".....P.........",
    "...X.....##....",
    ".........#.....",
    "....##.........",
    ".......X.......",
    "...............",
    "...............",
]


class Game(arcade.Window):
    def __init__(self):
        super().__init__(600, 440, "Ghostmine")
        self.background_color = (30, 30, 30)
        self.walls = set()
        self.boxes = set()

        for row_number, row in enumerate(MAP):
            for x, symbol in enumerate(row):
                cell = (x, 10 - row_number)
                if symbol == "#":
                    self.walls.add(cell)
                elif symbol == "X":
                    self.boxes.add(cell)
                elif symbol == "P":
                    self.player = cell

    def on_key_press(self, key, modifiers):
        directions = {
            arcade.key.W: (0, 1), arcade.key.UP: (0, 1),
            arcade.key.S: (0, -1), arcade.key.DOWN: (0, -1),
            arcade.key.A: (-1, 0), arcade.key.LEFT: (-1, 0),
            arcade.key.D: (1, 0), arcade.key.RIGHT: (1, 0),
        }
        if key in directions:
            dx, dy = directions[key]
            cell = (self.player[0] + dx, self.player[1] + dy)
            if (0 <= cell[0] < 15 and 0 <= cell[1] < 11
                    and cell not in self.walls and cell not in self.boxes):
                self.player = cell

    def square(self, cell, color):
        arcade.draw_lbwh_rectangle_filled(
            cell[0] * CELL, cell[1] * CELL, CELL, CELL, color
        )

    def on_draw(self):
        self.clear()
        for cell in self.walls:
            self.square(cell, (100, 100, 100))
        for cell in self.boxes:
            self.square(cell, (150, 90, 40))
        self.square(self.player, (50, 150, 230))


Game()
arcade.run()
