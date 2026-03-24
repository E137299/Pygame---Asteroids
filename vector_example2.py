import pygame
import random

class Particle:
    def __init__(self, x, y):
        # 1. POSITION: Where the particle is
        self.pos = pygame.Vector2(x, y)
        
        # 2. VELOCITY: A random direction and speed
        # We create a vector pointing up, then rotate it randomly
        self.vel = pygame.Vector2(0, -random.uniform(1, 3)).rotate(random.randint(0, 360))
        
        # 3. ACCELERATION: A constant force (like gravity) pulling down
        self.accel = pygame.Vector2(0, 0.1)

    def update(self):
        # Apply physics logic:
        # Acceleration changes Velocity, Velocity changes Position
        self.vel += self.accel
        self.pos += self.vel

    def draw(self, surface):
        # We use the vector directly in the draw call
        pygame.draw.circle(surface, (200, 100, 0), self.pos, 4)

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# Create a list of class instances
particles = []

running = True
while running:
    screen.fill((30, 30, 30))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Create a new particle at mouse position on click
        if event.type == pygame.MOUSEBUTTONDOWN:
            particles.append(Particle(event.pos[0], event.pos[1]))

    # Update and Draw all particles
    for p in particles[:]:
        p.update()
        p.draw(screen)
        
        # Remove if it goes off screen (Vector Y property)
        if p.pos.y > 600:
            particles.remove(p)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
