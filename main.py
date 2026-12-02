import pygame
import random

pygame.init()
pygame.mixer.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Survivor")
clock = pygame.time.Clock()

player_image = pygame.image.load("assets/player.png").convert_alpha()
enemy_image = pygame.image.load("assets/enemy.png").convert_alpha()
background = pygame.image.load("assets/background.png").convert()

shoot_sound = pygame.mixer.Sound("assets/shoot.wav")
hit_sound = pygame.mixer.Sound("assets/hit.wav")

player = player_image.get_rect()
player.centerx = WIDTH // 2
player.bottom = HEIGHT - 20
player_speed = 5

bullets = []
enemies = []

score = 0
lives = 3
font = pygame.font.Font(None, 36)

last_enemy = pygame.time.get_ticks()
last_shot = 0
running = True
game_over = False

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if game_over and event.key == pygame.K_r:
                score = 0
                lives = 3
                bullets.clear()
                enemies.clear()
                player.centerx = WIDTH // 2
                player.bottom = HEIGHT - 20
                game_over = False

    keys = pygame.key.get_pressed()

    if not game_over:
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= player_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += player_speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= player_speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += player_speed

        player.clamp_ip(screen.get_rect())

        now = pygame.time.get_ticks()
        if keys[pygame.K_SPACE] and now - last_shot > 300:
            bullets.append(pygame.Rect(player.centerx - 3, player.top, 6, 16))
            shoot_sound.play()
            last_shot = now

        if now - last_enemy > 1000:
            x = random.randint(20, WIDTH - 50)
            enemies.append(enemy_image.get_rect(topleft=(x, -40)))
            last_enemy = now

        for bullet in bullets[:]:
            bullet.y -= 8
            if bullet.bottom < 0:
                bullets.remove(bullet)

        for enemy in enemies[:]:
            enemy.y += 3
            if enemy.top > HEIGHT:
                enemies.remove(enemy)

        for bullet in bullets[:]:
            for enemy in enemies[:]:
                if bullet.colliderect(enemy):
                    bullets.remove(bullet)
                    enemies.remove(enemy)
                    score += 1
                    break

        for enemy in enemies[:]:
            if player.colliderect(enemy):
                enemies.remove(enemy)
                lives -= 1
                hit_sound.play()
                if lives <= 0:
                    game_over = True

    screen.blit(background, (0, 0))

    if not game_over:
        screen.blit(player_image, player)

    for bullet in bullets:
        pygame.draw.rect(screen, (100, 235, 255), bullet)

    for enemy in enemies:
        screen.blit(enemy_image, enemy)

    score_text = font.render("Score: " + str(score), True, (255, 255, 255))
    lives_text = font.render("Lives: " + str(lives), True, (255, 255, 255))
    screen.blit(score_text, (15, 15))
    screen.blit(lives_text, (WIDTH - 115, 15))

    if game_over:
        title = font.render("GAME OVER", True, (255, 220, 100))
        restart = font.render("Press R to restart", True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25)))
        screen.blit(restart, restart.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20)))

    pygame.display.flip()

pygame.quit()
