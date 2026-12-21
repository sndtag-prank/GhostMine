"""Заглушка карты. Будет заменена модулем карты Кобзаря (REQ-08, REQ-12)."""

COLS = 15
ROWS = 11


class GameMap:
    def __init__(self):
        self.start_pos = (7, 5)

    def in_bounds(self, x, y):
        return 0 <= x < COLS and 0 <= y < ROWS

    def is_walkable_for_player(self, x, y):
        return self.in_bounds(x, y)
