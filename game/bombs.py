class Bomb:
    def __init__(self):
        self.position = None
        self.timer = 0
        self.blast = set()
        self.flash_time = 0

    def place(self, x, y):
        if self.position is None:
            self.position = (x, y)
            self.timer = 2

    def update(self, dt, game_map):
        if self.blast:
            self.flash_time -= dt
            if self.flash_time <= 0.000001:
                self.blast = set()

        if self.position is None:
            return set()
        self.timer -= dt
        if self.timer > 0.000001:
            return set()

        x, y = self.position
        self.blast = {(x, y)}
        self.position = None
        self.flash_time = 0.3
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for step in (1, 2):
                cell = (x + dx * step, y + dy * step)
                if not game_map.in_bounds(*cell) or cell in game_map.walls:
                    break
                self.blast.add(cell)
                if cell in game_map.boxes:
                    game_map.boxes.remove(cell)
                    break
        return self.blast
