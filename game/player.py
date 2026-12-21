from .config import PLAYER_STEP_TIME

DELTAS = {
    "up": (0, 1),
    "down": (0, -1),
    "left": (-1, 0),
    "right": (1, 0),
}


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self._held = []
        self._cooldown = 0.0

    def press(self, direction):
        if direction in self._held:
            self._held.remove(direction)
        self._held.append(direction)
        self._cooldown = 0.0

    def release(self, direction):
        if direction in self._held:
            self._held.remove(direction)

    def _direction(self):
        held = set(self._held)
        if not held:
            return None
        dx = (1 if "right" in held else 0) - (1 if "left" in held else 0)
        dy = (1 if "up" in held else 0) - (1 if "down" in held else 0)
        if dx == 0 and dy == 0:
            return None
        if dx != 0 and dy != 0:
            return self._held[-1]
        if dx != 0:
            return "right" if dx > 0 else "left"
        return "up" if dy > 0 else "down"

    def update(self, dt, game_map):
        if self._cooldown > 0:
            self._cooldown -= dt
            if self._cooldown > 0:
                return
            self._cooldown = 0.0

        direction = self._direction()
        if direction is None:
            return

        dx, dy = DELTAS[direction]
        tx, ty = self.x + dx, self.y + dy
        if game_map.is_walkable_for_player(tx, ty):
            self.x, self.y = tx, ty
        self._cooldown = PLAYER_STEP_TIME
