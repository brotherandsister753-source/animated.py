import pygame
import sys
import os

# 🔹 Initialize Pygame
pygame.init()

# 🔹 Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Animated Character Engine")

# 🔹 Clock
clock = pygame.time.Clock()
FPS = 60

# 🔹 Colors
WHITE = (255, 255, 255)

# 🔹 --- Step 1: Load background ---
bg_path = input("Select background image path: ")
if not os.path.exists(bg_path):
    print("Background not found! Exiting...")
    sys.exit()
background = pygame.image.load(bg_path)
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# 🔹 --- Step 2: Load sprites ---
def load_sprites(action_name):
    print(f"Select number of frames for {action_name}:")
    n = int(input("> "))
    frames = []
    for i in range(n):
        path = input(f"Frame {i+1} path: ")
        if not os.path.exists(path):
            print(f"{path} not found! Exiting...")
            sys.exit()
        img = pygame.image.load(path)
        frames.append(img)
    return frames

print("Load walking frames")
walk_frames = load_sprites("walking")
print("Load jumping frames")
jump_frames = load_sprites("jumping")
print("Load fighting frames")
fight_frames = load_sprites("fighting")

# Initial character setup
char_rect = walk_frames[0].get_rect()
char_rect.topleft = (100, HEIGHT - char_rect.height - 50)

# 🔹 Movement variables
speed = 5
jump_speed = 15
gravity = 1
is_jumping = False
jump_vel = 0
current_action = "idle"
frame_index = 0
frame_counter = 0

# 🔹 Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    mouse_pressed = pygame.mouse.get_pressed()[0]
    mouse_x, mouse_y = pygame.mouse.get_pos()

    # 🔹 Determine action
    if mouse_pressed:
        char_rect.center = (mouse_x, mouse_y)
        current_action = "idle"
    elif keys[pygame.K_LEFT]:
        char_rect.x -= speed
        current_action = "walking"
    elif keys[pygame.K_RIGHT]:
        char_rect.x += speed
        current_action = "walking"
    elif keys[pygame.K_SPACE] and not is_jumping:
        is_jumping = True
        jump_vel = jump_speed
        current_action = "jumping"
    elif keys[pygame.K_f]:  # Press F to fight
        current_action = "fighting"
    else:
        current_action = "idle"

    # 🔹 Jumping
    if is_jumping:
        char_rect.y -= jump_vel
        jump_vel -= gravity
        if char_rect.y >= HEIGHT - char_rect.height - 50:
            char_rect.y = HEIGHT - char_rect.height - 50
            is_jumping = False
            current_action = "idle"

    # 🔹 Animation handling
    frame_counter += 1
    if frame_counter % 10 == 0:  # Adjust speed of animation
        frame_index += 1

    if current_action == "walking":
        if len(walk_frames) > 0:
            frame_index %= len(walk_frames)
            current_frame = walk_frames[frame_index]
    elif current_action == "jumping":
        if len(jump_frames) > 0:
            frame_index %= len(jump_frames)
            current_frame = jump_frames[frame_index]
    elif current_action == "fighting":
        if len(fight_frames) > 0:
            frame_index %= len(fight_frames)
            current_frame = fight_frames[frame_index]
    else:  # idle
        if len(walk_frames) > 0:
            current_frame = walk_frames[0]

    # 🔹 Draw everything
    screen.blit(background, (0,0))
    screen.blit(current_frame, char_rect.topleft)

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
sys.exit()
