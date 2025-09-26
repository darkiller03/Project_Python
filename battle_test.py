import pygame
import sys

# Initialize pygame
pygame.init()

# Screen settings
TILE_SIZE = 40
GRID_WIDTH, GRID_HEIGHT = 10, 10
SCREEN_WIDTH, SCREEN_HEIGHT = GRID_WIDTH * TILE_SIZE, GRID_HEIGHT * TILE_SIZE
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Battle Simulator Test")

# Colors
WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
BLUE = (50, 100, 255)   # Knight
RED = (200, 50, 50)     # Pikeman

# Units
knight = {"x": 2, "y": 5, "color": BLUE}
pikeman = {"x": 7, "y": 5, "color": RED}

# Game loop
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Key presses
    keys = pygame.key.get_pressed()

    # Move Knight (blue) with arrow keys
    if keys[pygame.K_LEFT] and knight["x"] > 0:
        knight["x"] -= 1
    if keys[pygame.K_RIGHT] and knight["x"] < GRID_WIDTH - 1:
        knight["x"] += 1
    if keys[pygame.K_UP] and knight["y"] > 0:
        knight["y"] -= 1
    if keys[pygame.K_DOWN] and knight["y"] < GRID_HEIGHT - 1:
        knight["y"] += 1

    # Move Pikeman (red) with ZQSD
    if keys[pygame.K_q] and pikeman["x"] > 0:   
        pikeman["x"] -= 1
    if keys[pygame.K_d] and pikeman["x"] < GRID_WIDTH - 1:  
        pikeman["x"] += 1
    if keys[pygame.K_z] and pikeman["y"] > 0:   
        pikeman["y"] -= 1
    if keys[pygame.K_s] and pikeman["y"] < GRID_HEIGHT - 1: 
        pikeman["y"] += 1

    # Draw background
    screen.fill(WHITE)

    # Draw grid
    for x in range(0, SCREEN_WIDTH, TILE_SIZE):
        for y in range(0, SCREEN_HEIGHT, TILE_SIZE):
            rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)
            pygame.draw.rect(screen, GRAY, rect, 1)

    # Draw units
    pygame.draw.circle(
        screen,
        knight["color"],
        (knight["x"] * TILE_SIZE + TILE_SIZE // 2,
         knight["y"] * TILE_SIZE + TILE_SIZE // 2),
        TILE_SIZE // 2 - 5,
    )

    pygame.draw.circle(
        screen,
        pikeman["color"],
        (pikeman["x"] * TILE_SIZE + TILE_SIZE // 2,
         pikeman["y"] * TILE_SIZE + TILE_SIZE // 2),
        TILE_SIZE // 2 - 5,
    )

    # Update display
    pygame.display.flip()
    clock.tick(5)  # Limit FPS
