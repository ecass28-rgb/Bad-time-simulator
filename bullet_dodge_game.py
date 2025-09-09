import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Constants for the display
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
FPS = 60

# Set up the display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Bullet Hell Simulation")

# Game clock to control frame rate
clock = pygame.time.Clock()

class Player(pygame.sprite.Sprite):
    """
    Represents the player character.
    """
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface([20, 20])
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50)
        self.speed = 5

    def update(self):
        """Handles player movement based on key presses."""
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed
        
        # Keep player within screen boundaries
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

class Bullet(pygame.sprite.Sprite):
    """
    Represents the projectiles the player must dodge.
    """
    def __init__(self, x, y, angle, speed):
        super().__init__()
        self.image = pygame.Surface([10, 10])
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Calculate velocity based on angle
        self.speed_x = speed * math.cos(math.radians(angle))
        self.speed_y = speed * math.sin(math.radians(angle))

    def update(self):
        """Moves the bullet and removes it if it goes off-screen."""
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        
        if not screen.get_rect().colliderect(self.rect):
            self.kill()

def spawn_bullets(bullets, player_pos):
    """Spawns different patterns of bullets based on the game time."""
    # Simple downward spray
    if pygame.time.get_ticks() % 1200 < 500:
        angle_start = random.randint(0, 180)
        for i in range(5):
            angle = angle_start + (i * 20) - 40
            bullets.add(Bullet(SCREEN_WIDTH // 2, 50, angle, 5))
    # Circular pattern
    elif pygame.time.get_ticks() % 1200 > 600:
        num_bullets = 20
        for i in range(num_bullets):
            angle = (360 / num_bullets) * i
            bullets.add(Bullet(SCREEN_WIDTH // 2, 50, angle, 4))
    
def main():
    """Main game loop."""
    player = Player()
    bullets = pygame.sprite.Group()
    all_sprites = pygame.sprite.Group(player)

    game_over = False
    
    while not game_over:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True

        # Game logic updates
        all_sprites.update()
        spawn_bullets(bullets, player.rect.center)
        all_sprites.add(bullets)
            
        # Collision detection
        if pygame.sprite.spritecollide(player, bullets, True):
            game_over = True
            print("Game Over!")

        # Drawing
        screen.fill(BLACK)
        all_sprites.draw(screen)
        pygame.display.flip()
        
        # Cap the frame rate
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
