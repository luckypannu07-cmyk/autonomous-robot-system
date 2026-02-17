WIDTH, HEIGHT = 900, 650
GRID_SIZE = 20

COLS = WIDTH // GRID_SIZE
ROWS = HEIGHT // GRID_SIZE

class OccupancyGrid:
    def __init__(self):
        self.grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

    def world_to_grid(self, x, y):
        return int(y // GRID_SIZE), int(x // GRID_SIZE)

    def mark_obstacle(self, x, y):
        r, c = self.world_to_grid(x, y)
        if 0 <= r < ROWS and 0 <= c < COLS:
            self.grid[r][c] = 1
