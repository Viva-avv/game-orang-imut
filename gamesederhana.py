import pygame, random

pygame.init()

# Ukuran layar
WIDTH, HEIGHT = 480, 320
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Warna
PURPLE = (80, 60, 100)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Sprite player
player = pygame.Rect(WIDTH//2, HEIGHT-50, 32, 32)

# Objek jatuh (hati)
hearts = []
for _ in range(4):
    hearts.append(pygame.Rect(random.randint(0, WIDTH-20), random.randint(-200, -20), 20, 20))

score = 0
lives = 3
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Gerak pemain
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= 5
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += 5

    # Gerak hati jatuh
    for heart in hearts:
        heart.y += 4
        if heart.y > HEIGHT:
            heart.y = random.randint(-100, -20)
            heart.x = random.randint(0, WIDTH-20)
            lives -= 1  # jatuh tidak diambil, nyawa berkurang
        if heart.colliderect(player):
            heart.y = random.randint(-100, -20)
            heart.x = random.randint(0, WIDTH-20)
            score += 1

    # Gambar
    screen.fill(PURPLE)
    pygame.draw.rect(screen, WHITE, player)  # pemain
    for heart in hearts:
        pygame.draw.rect(screen, RED, heart)  # hati

    # Teks skor & nyawa
    font = pygame.font.Font(None, 36)
    score_text = font.render(f"Score: {score}", True, WHITE)
    lives_text = font.render(f"Lives: {lives}", True, WHITE)
    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (WIDTH-120, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
