import pygame

class Spaceship(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        #store original to prevent degradation
        self.original_image = pygame.image.load("spaceship.png").convert_alpha()
        self.image = self.original_image

        self.pos = pygame.Vector2(400,300)
        self.rect = self.image.get_rect(center = self.pos)

        self.angle = 0
        self.vel = pygame.Vector2(self.angle,0)
        
    
        self.rect = self.image.get_rect(center = self.pos)

    def update(self):
        # Apply movement
        self.pos += self.vel
        self.vel *= 0.95
        self.pos.x %= WIDTH
        self.pos.y %= HEIGHT
        # Keep the rect center glued to the position vector
        self.rect.center = self.pos

    def rotate(self, amount):
        self.angle += amount
        # 2. Always rotate from the CLEAN original image
        # Use negative angle because pygame rotates counter-clockwise
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        
        # 3. Recalculate rect size and fix it to the current position
        self.rect = self.image.get_rect(center=self.pos)

    def accelerate(self):
        self.vel += (1,1)
        self.pos + self.vel
        self.rect.center = self.pos

    
    def accelerate(self):
        # If your ship image naturally faces UP, use (0, -1)
        # If your ship image naturally faces RIGHT, use (1, 0)
        direction_vector = pygame.math.Vector2(0, -1) 
        
        # Rotate that direction by our current angle
        # We use negative self.angle because Pygame rotates CCW
        thrust = direction_vector.rotate(-self.angle)
        
        # Add thrust to velocity
        self.vel += thrust * 0.5 
        
        # DO NOT update self.pos here. 
        # Let your update() function handle the movement.



# Initialize engine and setup display constants
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()  # Controls frame rate
font = pygame.font.SysFont("Arial", 48)

ships = pygame.sprite.Group()
ship = Spaceship()
ships.add(ship)



running = True
while running:
    screen.fill((30, 30, 30))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: 
        ship.rotate(1)
    if keys[pygame.K_RIGHT]: 
        ship.rotate(-1)
    if keys[pygame.K_UP]: 
        ship.accelerate()

    ship.update()
    ships.draw(screen)
    pygame.display.flip()
    pygame.time.Clock().tick(60)
