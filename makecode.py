import pygame, random, sys

pygame.init()

# Ukuran layar
WIDTH, HEIGHT = 480, 320
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Heart Catch Game")
clock = pygame.time.Clock()

# Warna
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Load gambar
player_img = pygame.image.load("brook.jfif").convert_alpha()
heart_img = pygame.image.load("mangga.png").convert_alpha()

# Skala gambar biar pas
player_img = pygame.transform.scale(player_img, (40, 40))
heart_img = pygame.transform.scale(heart_img, (35, 35))

# Sprite pemain
player = pygame.Rect(WIDTH // 2, HEIGHT - 60, 40, 40)

# Sprite hati
hearts = []
for _ in range(3):
    hearts.append(pygame.Rect(random.randint(0, WIDTH - 25),
                            random.randint(-200, -20), 25, 25))

# Variabel permainan
score = 0
lives = 3
running = True
font = pygame.font.Font(None, 36)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Gerak pemain
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= 7
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += 7

    # Gerak hati
    for heart in hearts:
        heart.y += 2
        # Hati jatuh ke bawah → nyawa berkurang
        if heart.y > HEIGHT:
            heart.y = random.randint(-100, -20)
            heart.x = random.randint(0, WIDTH - 25)
            lives -= 1

        # Hati tertangkap pemain
        if heart.colliderect(player):
            heart.y = random.randint(-100, -20)
            heart.x = random.randint(0, WIDTH - 25)
            score += 1

    # Cek game over
    if lives <= 0:
        screen.fill(BLACK)
        over_text = font.render("GAME OVER", True, WHITE)
        score_text = font.render(f"Final Score: {score}", True, WHITE)
        screen.blit(over_text, (WIDTH // 2 - 80, HEIGHT // 2 - 30))
        screen.blit(score_text, (WIDTH // 2 - 90, HEIGHT // 2 + 10))
        pygame.display.flip()
        pygame.time.wait(3000)
        pygame.quit()
        sys.exit()

    # Gambar latar
    screen.fill(BLACK)
    screen.blit(player_img, player.topleft)

    # Gambar hati
    for heart in hearts:
        screen.blit(heart_img, heart.topleft)

    # Gambar skor & nyawa
    score_text = font.render(f"Score: {score}", True, WHITE)
    lives_text = font.render(f"Lives: {lives}", True, WHITE)
    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (WIDTH - 120, 10))

    pygame.display.flip()
    clock.tick(60)
