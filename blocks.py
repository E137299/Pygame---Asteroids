import pygame

# -----------------------------
# Setup
# -----------------------------
pygame.init()

TILE_SIZE = 60
ROWS, COLS = 6, 8
WIDTH, HEIGHT = COLS * TILE_SIZE, ROWS * TILE_SIZE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Bloxorz")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# -----------------------------
# Colors
# -----------------------------
WHITE = (240, 240, 240)
GRAY = (180, 180, 180)
BLUE = (60, 120, 255)
BLACK = (0, 0, 0)
RED = (200, 50, 50)

GRID_COLOR = BLACK
GRID_WIDTH = 2

# -----------------------------
# Levels
# 0 = empty, 1 = tile, 2 = goal
# -----------------------------
levels = [
    [
        [0, 0, 1, 1, 1, 0, 0, 0],
        [0, 1, 1, 1, 1, 1, 0, 0],
        [1, 1, 1, 2, 1, 1, 1, 0],
        [0, 1, 1, 1, 1, 1, 0, 0],
        [0, 0, 1, 1, 1, 0, 0, 0],
        [0, 0, 0, 1, 0, 0, 0, 0],
    ],
    [
        [0, 0, 1, 1, 1, 1, 0, 0],
        [0, 1, 1, 1, 0, 1, 1, 0],
        [1, 1, 1, 1, 0, 1, 2, 0],
        [0, 1, 1, 1, 1, 1, 1, 0],
        [0, 0, 1, 1, 1, 0, 0, 0],
        [0, 0, 0, 1, 0, 0, 0, 0],
    ],
]

# -----------------------------
# Block Class
# -----------------------------
class Block:
    def __init__(self):
        self.row = 2
        self.col = 2
        self.state = "standing"  # standing, horizontal, vertical

    def move(self, dr, dc):
        if self.state == "standing":
            if dr == 1:        # down
                self.row += 1
                self.state = "vertical"
            elif dr == -1:     # up
                self.row -= 2
                self.state = "vertical"
            elif dc == 1:      # right
                self.col += 1
                self.state = "horizontal"
            elif dc == -1:     # left
                self.col -= 2
                self.state = "horizontal"

        elif self.state == "horizontal":
            if dc == 1:        # right → standing
                self.col += 2
                self.state = "standing"
            elif dc == -1:     # left → standing
                self.col -= 1
                self.state = "standing"
            else:              # up/down slide
                self.row += dr

        elif self.state == "vertical":
            if dr == 1:        # down → standing
                self.row += 2
                self.state = "standing"
            elif dr == -1:     # up → standing
                self.row -= 1
                self.state = "standing"
            else:              # left/right slide
                self.col += dc

    def tiles_occupied(self):
        if self.state == "standing":
            return [(self.row, self.col)]
        elif self.state == "horizontal":
            return [(self.row, self.col), (self.row, self.col + 1)]
        else:  # vertical
            return [(self.row, self.col), (self.row + 1, self.col)]

    def is_valid(self, level):
        for r, c in self.tiles_occupied():
            if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                return False
            if level[r][c] == 0:
                return False

        # Cannot stand partially on a goal
        if self.state != "standing":
            for r, c in self.tiles_occupied():
                if level[r][c] == 2:
                    return False

        return True

    def reached_goal(self, level):
        if self.state == "standing":
            r, c = self.tiles_occupied()[0]
            return level[r][c] == 2
        return False

    def draw(self, surface):
        for r, c in self.tiles_occupied():
            pygame.draw.rect(
                surface,
                BLUE,
                (c * TILE_SIZE, r * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            )

# -----------------------------
# Game State
# -----------------------------
current_level = 0
level = levels[current_level]
block = Block()
game_over = False
game_won = False

# -----------------------------
# Main Loop
# -----------------------------
running = True
while running:
    clock.tick(10)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if game_over or game_won:
                if event.key == pygame.K_r:
                    current_level = 0
                    level = levels[current_level]
                    block = Block()
                    game_over = False
                    game_won = False

            else:
                if event.key == pygame.K_LEFT:
                    block.move(0, -1)
                elif event.key == pygame.K_RIGHT:
                    block.move(0, 1)
                elif event.key == pygame.K_UP:
                    block.move(-1, 0)
                elif event.key == pygame.K_DOWN:
                    block.move(1, 0)

                if not block.is_valid(level):
                    game_over = True
                elif block.reached_goal(level):
                    current_level += 1
                    if current_level < len(levels):
                        level = levels[current_level]
                        block = Block()
                    else:
                        game_won = True

    # -----------------------------
    # Draw
    # -----------------------------
    screen.fill(WHITE)

    for r in range(ROWS):
        for c in range(COLS):
            if level[r][c] == 1:
                color = GRAY
            elif level[r][c] == 2:
                color = RED
            else:
                continue

            pygame.draw.rect(
                screen,
                color,
                (c * TILE_SIZE, r * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            )

    block.draw(screen)

    # Draw grid lines (solid black)
    for r in range(ROWS + 1):
        pygame.draw.line(
            screen,
            GRID_COLOR,
            (0, r * TILE_SIZE),
            (WIDTH, r * TILE_SIZE),
            GRID_WIDTH
        )

    for c in range(COLS + 1):
        pygame.draw.line(
            screen,
            GRID_COLOR,
            (c * TILE_SIZE, 0),
            (c * TILE_SIZE, HEIGHT),
            GRID_WIDTH
        )

    # UI text
    level_text = font.render(f"Level {current_level + 1}", True, BLACK)
    screen.blit(level_text, (10, 10))

    if game_over:
        msg = font.render("Game Over — Press R", True, BLACK)
        screen.blit(msg, (WIDTH // 2 - 160, HEIGHT // 2))

    if game_won:
        msg = font.render("You Win! — Press R", True, BLACK)
        screen.blit(msg, (WIDTH // 2 - 170, HEIGHT // 2))

    pygame.display.flip()

pygame.quit()
