import pygame
import random

# Initialize engine and setup display constants
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()  # Controls frame rate
font = pygame.font.SysFont("Arial", 48)

class Bullet:
    def __init__(self, pos, angle):
        # Start at ship position; velocity is rotated to match ship's heading
        self.pos = pygame.Vector2(pos)
        self.vel = pygame.Vector2(0, -7).rotate(angle)
        self.radius = 2

    def update(self):
        self.pos += self.vel

    def draw(self, surface):
        pygame.draw.circle(surface, (255, 255, 0), (int(self.pos.x), int(self.pos.y)), self.radius)

class Asteroid:
    def __init__(self, pos=None, radius=40):
        if pos:
            self.pos = pygame.Vector2(pos)
        else:
            # Logic to ensure asteroids don't spawn directly on top of the player
            self.pos = pygame.Vector2(random.randint(0, WIDTH), random.randint(0, HEIGHT))
            while self.pos.distance_to(pygame.Vector2(WIDTH//2, HEIGHT//2)) < 100:
                self.pos = pygame.Vector2(random.randint(0, WIDTH), random.randint(0, HEIGHT))
        
        self.vel = pygame.Vector2(random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5))
        self.radius = radius

    def update(self):
        self.pos += self.vel
        # "Screen Wrap": appearing on the opposite side when moving off-screen
        self.pos.x %= WIDTH
        self.pos.y %= HEIGHT

    def draw(self, surface):
        # Draw asteroid as an unfilled circle (width=2)
        pygame.draw.circle(surface, (150, 150, 150), (int(self.pos.x), int(self.pos.y)), self.radius, 2)

class Spaceship:
    def __init__(self):
        self.pos = pygame.Vector2(WIDTH // 2, HEIGHT // 2)
        self.vel = pygame.Vector2(0, 0)
        self.angle = 0
        self.radius = 12 # Used for circular collision detection

    def rotate(self, dir):
        self.angle += dir * 5

    def accelerate(self):
        # Apply force in the direction the ship is currently facing
        accel = pygame.Vector2(0, -0.2).rotate(self.angle)
        self.vel += accel

    def update(self):
        self.pos += self.vel
        self.vel *= 0.99 # Drag/Friction to eventually stop the ship
        self.pos.x %= WIDTH
        self.pos.y %= HEIGHT

    def draw(self, surface):
        # Calculate triangle vertices relative to center and rotation
        points = [
            self.pos + pygame.Vector2(0, -30).rotate(self.angle),
            self.pos + pygame.Vector2(-15, 10).rotate(self.angle),
            self.pos + pygame.Vector2(15, 10).rotate(self.angle)
        ]
        pygame.draw.polygon(surface, (255, 255, 255), points, 2)

def main():
    # Game State Objects
    ship = Spaceship()
    bullets = []
    asteroids = [Asteroid() for _ in range(5)]
    running = True
    game_over = False

    while running:
        screen.fill((0, 0, 0)) # Clear frame

        # Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and not game_over:
                if event.key == pygame.K_SPACE:
                    bullets.append(Bullet(ship.pos, ship.angle))
            if event.type == pygame.KEYDOWN and game_over:
                if event.key == pygame.K_r: # Restart game loop
                    main()
                    return

        if not game_over:
            # Continuous input handling (for smooth movement)
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]: ship.rotate(-1)
            if keys[pygame.K_RIGHT]: ship.rotate(1)
            if keys[pygame.K_UP]: ship.accelerate()

            ship.update()
            
            # Clean up bullets that leave the screen
            for b in bullets[:]:
                b.update()
                if b.pos.x < 0 or b.pos.x > WIDTH or b.pos.y < 0 or b.pos.y > HEIGHT:
                    bullets.remove(b)

            for a in asteroids:
                a.update()
                # Check if asteroid hits player
                if ship.pos.distance_to(a.pos) < (ship.radius + a.radius):
                    game_over = True

            # Collision: Bullets vs Asteroids
            for b in bullets[:]:
                for a in asteroids[:]:
                    if b.pos.distance_to(a.pos) < a.radius:
                        if b in bullets: bullets.remove(b)
                        # Split large asteroids into two smaller ones
                        if a.radius > 15:
                            asteroids.append(Asteroid(a.pos, a.radius // 2))
                            asteroids.append(Asteroid(a.pos, a.radius // 2))
                        asteroids.remove(a)
                        break

        # Rendering
        if not game_over:
            ship.draw(screen)
        else:
            msg = font.render("GAME OVER - Press R to Restart", True, (255, 0, 0))
            screen.blit(msg, (WIDTH // 2 - 250, HEIGHT // 2))

        for b in bullets: b.draw(screen)
        for a in asteroids: a.draw(screen)

        pygame.display.flip() # Update the full display
        clock.tick(60)        # Maintain 60 FPS

    pygame.quit()

if __name__ == "__main__":
    main()
