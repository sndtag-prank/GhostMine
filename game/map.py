MAP = [
    "###############",
    "#P.X....#..G.E#",
    "#.#.#.#.#.#.#.#",
    "#...#..X..#...#",
    "#X#.#.#.#.#.#X#",
    "#.....M.......#",
    "#.#.#.#.#.#.#.#",
    "#..X..#...X...#",
    "#.#.#.#.#.#.#.#",
    "#G....X...#...#",
    "###############",
]
COLS = len(MAP[0])
ROWS = len(MAP)


class GameMap:
    def __init__(self):
        self.walls = set()
        self.boxes = set()
        self.ghosts = []
        self.monsters = []
        for y, row in enumerate(reversed(MAP)):
            for x, tile in enumerate(row):
                if tile == "#":
                    self.walls.add((x, y))
                elif tile == "X":
                    self.boxes.add((x, y))
                elif tile == "P":
                    self.start_pos = (x, y)
                elif tile == "E":
                    self.exit_pos = (x, y)
                elif tile == "G":
                    self.ghosts.append((x, y))
                elif tile == "M":
                    self.monsters.append((x, y))

    def in_bounds(self, x, y):
        return 0 <= x < COLS and 0 <= y < ROWS

    def is_walkable_for_player(self, x, y):
        return (self.in_bounds(x, y) and (x, y) not in self.walls
                and (x, y) not in self.boxes)
