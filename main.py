import pygame
from settings import *
from player import Player
from bullet import Bullet
from enemy import Enemy
from fragment import Fragment
import random

pygame.init()
pygame.mixer.init()
pygame.mouse.set_visible(False)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Digital Purge")

shoot_sound = pygame.mixer.Sound("shoot.wav")
explosion_sound = pygame.mixer.Sound("explosion.wav")

clock = pygame.time.Clock()
running = True
game_over = False
paused = False

shake_intensity = 0
flash_alpha = 0
explosion_radius = 0
exploding = False

player = Player()
bullets = []
enemies = []

wave = 1
enemies_to_spawn = 5
enemies_spawned = 0
spawn_delay = 60
spawn_timer = 0

score = 0
font = pygame.font.SysFont(None, 36)

fragments = []

def draw_grid(screen):
    grid_color = (20, 40, 80)
    grid_spacing = 40

    for x in range(0, WIDTH, grid_spacing):
        pygame.draw.line(screen, grid_color, (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, grid_spacing):
        pygame.draw.line(screen, grid_color, (0, y), (WIDTH, y))

while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not game_over and event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            bullet = Bullet(player.rect.centerx, player.rect.centery, mouse_x, mouse_y)
            bullets.append(bullet)
            shoot_sound.play()

        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                # Reset everything
                player.health = 100
                bullets.clear()
                enemies.clear()
                score = 0
                wave = 1
                enemies_to_spawn = 5
                enemies_spawned = 0
                spawn_delay = 60
                game_over = False
                flash_alpha = 0
                explosion_radius = 0
                exploding = False
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                paused = not paused


    if not game_over and not paused and not exploding:
        player.handle_input()

        spawn_timer += 1

        if enemies_spawned < enemies_to_spawn:
            if spawn_timer > spawn_delay:
                enemies.append(Enemy(speed=1 + wave * 0.3))
                enemies_spawned += 1
                spawn_timer = 0

        for bullet in bullets:
            bullet.update()

        bullets = [b for b in bullets if not b.is_off_screen()]

        for enemy in enemies:
            enemy.update(player)

        # Bullet collisions
        for bullet in bullets[:]:
            for enemy in enemies[:]:
                if bullet.get_rect().colliderect(enemy.rect):
                    bullets.remove(bullet)
                    enemies.remove(enemy)
                    score += 1
                    break

        if enemies_spawned == enemies_to_spawn and len(enemies) == 0:
            wave += 1
            enemies_to_spawn += 3
            enemies_spawned = 0
            spawn_delay = max(20, spawn_delay - 5)

        # Player damage
        for enemy in enemies[:]:
            if enemy.rect.colliderect(player.rect):
                enemies.remove(enemy)
                player.health -= 10
                shake_intensity = 8

        if player.health <= 0 and not exploding:
            exploding = True
            flash_alpha = 255
            explosion_radius = 10
            explosion_sound.play()
            
            # Create shatter fragments
            for _ in range(25):
                fragments.append(Fragment(player.rect.centerx, player.rect.centery))

    shake_x = 0
    shake_y = 0

    if shake_intensity > 0:
        shake_x = random.randint(-shake_intensity, shake_intensity)
        shake_y = random.randint(-shake_intensity, shake_intensity)
        shake_intensity -= 1
    
    screen.fill((5, 10, 25))
    
    temp_surface = pygame.Surface((WIDTH, HEIGHT))
    temp_surface.fill((5, 10, 25))
    draw_grid(temp_surface)

    # White flash
    if flash_alpha > 0:
        flash_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        flash_surface.fill((255, 255, 255, max(0, min(255, flash_alpha))))
        temp_surface.blit(flash_surface, (0, 0))

    if not exploding:
        player.draw(temp_surface)
        
    for fragment in fragments:
        fragment.draw(temp_surface)

    for bullet in bullets:
        bullet.draw(temp_surface)

    for enemy in enemies:
        enemy.draw(temp_surface)

    # Explosion effect
    if exploding:
        pygame.draw.circle(temp_surface, BLUE, player.rect.center, explosion_radius, 4)

    # Update fragments
    for fragment in fragments[:]:
        fragment.update()
        if fragment.life <= 0:
            fragments.remove(fragment)

    # Explosion
    if exploding:
        explosion_radius += 8
        flash_alpha -= 10

        if flash_alpha <= 0:
            game_over = True
            exploding = False

    # Blit shaken world
    screen.blit(temp_surface, (shake_x, shake_y))

    # HUD
    wave_text = font.render(f"Wave: {wave}", True, BLUE)
    screen.blit(wave_text, (10, 80))

    # Score
    score_text = font.render(f"Score: {score}", True, GREEN)
    screen.blit(score_text, (10, 10))

    # Health bar
    pygame.draw.rect(screen, RED, (10, 50, 200, 20))
    pygame.draw.rect(screen, GREEN, (10, 50, 2 * player.health, 20))

    # Scope
    mouse_x, mouse_y = pygame.mouse.get_pos()

    scope_size = 30
    corner_length = 8
    color = RED
    # Top-left corner
    pygame.draw.line(screen, color, 
                     (mouse_x - scope_size//2, mouse_y - scope_size//2), 
                     (mouse_x - scope_size//2 + corner_length, mouse_y - scope_size//2), 3)
    pygame.draw.line(screen, color, 
                     (mouse_x - scope_size//2, mouse_y - scope_size//2), 
                     (mouse_x - scope_size//2, mouse_y - scope_size//2 + corner_length), 3)

    # Top-right corner
    pygame.draw.line(screen, color, 
                     (mouse_x + scope_size//2, mouse_y - scope_size//2), 
                     (mouse_x + scope_size//2 - corner_length, mouse_y - scope_size//2), 3)
    pygame.draw.line(screen, color, 
                     (mouse_x + scope_size//2, mouse_y - scope_size//2), 
                     (mouse_x + scope_size//2, mouse_y - scope_size//2 + corner_length), 3)

    # Bottom-left corner
    pygame.draw.line(screen, color, 
                     (mouse_x - scope_size//2, mouse_y + scope_size//2), 
                     (mouse_x - scope_size//2 + corner_length, mouse_y + scope_size//2), 3)
    pygame.draw.line(screen, color, 
                     (mouse_x - scope_size//2, mouse_y + scope_size//2), 
                     (mouse_x - scope_size//2, mouse_y + scope_size//2 - corner_length), 3)

    # Bottom-right corner
    pygame.draw.line(screen, color, 
                     (mouse_x + scope_size//2, mouse_y + scope_size//2), 
                     (mouse_x + scope_size//2 - corner_length, mouse_y + scope_size//2), 3)
    pygame.draw.line(screen, color, 
                     (mouse_x + scope_size//2, mouse_y + scope_size//2), 
                     (mouse_x + scope_size//2, mouse_y + scope_size//2 - corner_length), 3)

    # Overlays (game over / pause)
    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        over_text = font.render("SYSTEM FAILURE", True, RED)
        restart_text = font.render("Press R to Reboot", True, GREEN)

        over_rect = over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20))

        screen.blit(over_text, over_rect)
        screen.blit(restart_text, restart_rect)

    if paused:
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(150)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        pause_text = font.render("SYSTEM PAUSED", True, BLUE)
        pause_rect = pause_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(pause_text, pause_rect)

    pygame.display.flip()

pygame.quit()