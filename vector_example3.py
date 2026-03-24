import pygame

class PlayerRect:
    def __init__(self, x, y):
        # 1. Physical Properties (Vectors)
        self.pos = pygame.Vector2(x, y)
        self.vel = pygame.Vector2(0, 0)
        # This vector points where the front of the rectangle is facing
        self.dir = pygame.Vector2(0, -1) 
        
        # 2. Visual Properties
        self.original_image = pygame.Surface((50, 30), pygame.SRCALPHA)
        self.original_image.fill((0, 255, 100)) # Green rectangle
        self.image = self.original_image
        
        self.angle = 0
        self.speed = 5

    def rotate(self, rotation_speed):
        # Change the angle
        self.angle += rotation_speed
        # Update the direction vector to match the new angle
        # (Rotate the original "Up" vector by the current angle)
        self.dir = pygame.Vector2(0, -1).rotate(-self.angle)

    def move(self, forward=True):
        if forward:
            self.vel = self.dir * self.speed
        else:
            self.vel = self.dir * -self.speed
        
        self.pos += self.vel

    def draw(self, surface):
        # A. Rotate the actual image surface
        # Note: we use -self.angle because pygame's rotate is counter-clockwise
        rotated_image = pygame.transform.rotate(self.original_image, self.angle)
        
        # B. Center the rotated image on our position vector
        # This prevents the "wobble" effect during rotation
        rect = rotated_image.get_rect(center=(self.pos.x, self.pos.y))
        
        # C. Blit to the screen
        surface.blit(rotated_image, rect)

    def stop(self):
        self.vel = pygame.Vector2(0, 0)

def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()
    
    player = PlayerRect(400, 300)
    
    running = True
    while running:
        screen.fill((30, 30, 30))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Input handling
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:  player.rotate(5)
        if keys[pygame.K_RIGHT]: player.rotate(-5)
        
        if keys[pygame.K_UP]:
            player.move(forward=True)
        elif keys[pygame.K_DOWN]:
            player.move(forward=False)
        else:
            player.stop()

        # Update and Draw
        player.draw(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
