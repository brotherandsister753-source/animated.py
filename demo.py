import pygame
import sys

# Pygame initialize karo
pygame.init()

# Window size
WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame Test Window")

# Clock for FPS control
clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Screen fill
    screen.fill(BLUE)
    
    # Update display
    pygame.display.flip()
    
    # Limit FPS to 60
    clock.tick(60)

# Quit Pygame
pygame.quit()
sys.exit()
