import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pos = pygame.Vector2(400, 300)
speed = 4

running = True
while running:
    screen.fill((30, 30, 30))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. Get Mouse Position as a Vector
    mouse_pos = pygame.Vector2(pygame.mouse.get_pos())

    # 2. Calculate Direction (Target - Current)
    if pos.distance_to(mouse_pos) > 5: # Avoid jittering when close
        direction = (mouse_pos - pos).normalize()
        
        # 3. Move
        pos += direction * speed

    # 4. Draw
    pygame.draw.circle(screen, (0, 255, 255), pos, 15)
    
    pygame.display.flip()
    pygame.time.Clock().tick(60)
