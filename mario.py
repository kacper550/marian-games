import pygame
import sys

pygame.init()

# Okno
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Mario (kacper edition)")

clock = pygame.time.Clock()

# Kolory
WHITE = (255,255,255)
BLACK = (0,0,0)
PURPLE = (255,0,255)
BLUE = (135,206,235)
GREEN = (50,200,50)
RED = (200,50,50)
font = pygame.font.SysFont("Arial", 30)

# Gracz
player = pygame.Rect(100, 300, 40, 50)
player_img_right = pygame.image.load("marian.png").convert_alpha()
player_img_left = pygame.transform.flip(player_img_right, True, False)
direction=1
#player_img = pygame.transform.scale(player_img, (player.width, player.height))
vel_y = 0
gravity = 0.5
jump_power = -10
speed = 5
on_ground = False
score = 0
# Platformy
level_with=2000
level_x=0
platforms = [
    pygame.Rect(0, 350, level_with, 50),
    pygame.Rect(200, 280, 120, 20),
    pygame.Rect(400, 220, 120, 20),
    pygame.Rect(600, 180, 120, 20),
    pygame.Rect(800, 220, 120, 20),
    pygame.Rect(1000, 180, 120, 20),
    pygame.Rect(1400, 180, 120, 20),
    pygame.Rect(1600, 220, 120, 20),
    pygame.Rect(1800, 180, 120, 20),
]

# Przeciwnik
enemy = pygame.Rect(500, 310, 40, 40)
enemy_dir = 2

start_time = pygame.time.get_ticks()
last_time=start_time

running = True
while running:
 
    current_time = pygame.time.get_ticks()
    elapsed_time = (current_time - start_time) / 1000
    time = current_time-last_time
    last_time = current_time
    if time <1:
        time = 1
 
    screen.fill(BLUE)

    # Eventy
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    # Ruch poziomy (A/D)
    if keys[pygame.K_a]:
        player.x -= speed
        direction=-1
    if keys[pygame.K_d]:
        player.x += speed
        direction=1

    if player.x <0:
        player.x=0
    if player.x >= level_with-10:
        player.x = level_with -1 -10


    # Skok (W)
    if keys[pygame.K_w] and on_ground:
        vel_y = jump_power

    # Grawitacja
    vel_y += gravity
    player.y += vel_y
    on_ground = False

    # Kolizje z platformami
    for p in platforms:
        if player.colliderect(p) and vel_y > 0:
            player.bottom = p.top
            vel_y = 0
            on_ground = True

    # Wróg (prosty patrol)
    enemy.x += enemy_dir
    if enemy.left < 400 or enemy.right > 700:
        enemy_dir *= -1

    # Kolizja z wrogiem
    if player.colliderect(enemy):
        if vel_y > 0:  # skok na wroga
            enemy.x = -100  # "usuń"
            vel_y = jump_power / 2
        else:
            print("Game Over")
            running = False

    if player.x <WIDTH/2:
       level_x=0
    elif player.x >=level_with -WIDTH/2:
       level_x=level_with -WIDTH
    else:
       level_x = player.x-WIDTH/2





    # Rysowanie
    #pygame.draw.rect(screen, BLACK,
                 #(player.x - level_x, player.y, player.width, player.height))
    #screen.blit(player_img, (player.x - level_x, player.y))
    if direction == -1:  # lewo
        screen.blit(player_img_left, (player.x - level_x, player.y))
    else:  # prawo
        screen.blit(player_img_right, (player.x - level_x, player.y))
    pygame.draw.rect(screen, PURPLE, (enemy.x - level_x, enemy.y, enemy.width, enemy.height))

    for p in platforms:
        pygame.draw.rect(screen, (100,100,100), (p.x - level_x, p.y, p.width, p.height))

    score_text = font.render(f"Punkty: {score}", True, RED)
    screen.blit(score_text, (650, 20))

    fps = 1000/time   
    fps_text = font.render(f"FPS: {fps:.2f}", True, WHITE)
    fps_text2 = font.render(f"FPS: {fps:.2f}", True, BLACK)
    fps_x=20
    fps_y=20
    screen.blit(fps_text2, (fps_x-1, fps_y))
    screen.blit(fps_text2, (fps_x+1, fps_y))
    screen.blit(fps_text2, (fps_x, fps_y-1))
    screen.blit(fps_text2, (fps_x, fps_y+1))
    screen.blit(fps_text, (fps_x, fps_y))

    time_text = font.render(f"TIME: {elapsed_time}", True, WHITE)
    screen.blit(time_text, (200, 20))

    pygame.display.update()
    clock.tick(60)

pygame.quit()