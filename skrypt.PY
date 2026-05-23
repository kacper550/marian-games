print("hello")
print("kacper")

import pygame
import random
import sys

pygame.init()

# Ustawienia okna
WIDTH = 400
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

# Kolory
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLUE = (135, 206, 235)
YELLOW = (255, 255, 0)

# Ptak
bird_x = 80
bird_y = HEIGHT // 2
bird_radius = 15
bird_velocity = 0
gravity = 0.5
jump = -8

# Rury
pipe_width = 60
pipe_gap = 150
pipe_velocity = 3

pipes = []

def create_pipe():
    height = random.randint(100, 400)
    top = pygame.Rect(WIDTH, 0, pipe_width, height)
    bottom = pygame.Rect(WIDTH, height + pipe_gap, pipe_width, HEIGHT)
    return top, bottom

# Wynik
score = 0

def draw_text(text, x, y):
    img = font.render(text, True, WHITE)
    screen.blit(img, (x, y))

# Dodaj pierwszą rurę
pipes.append(create_pipe())

running = True
while running:
    screen.fill(BLUE)

    # Eventy
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_velocity = jump

    # Fizyka ptaka
    bird_velocity += gravity
    bird_y += bird_velocity

    # Rysowanie ptaka
    pygame.draw.circle(screen, YELLOW, (bird_x, int(bird_y)), bird_radius)

    # Rury
    new_pipes = []
    for top, bottom in pipes:
        top.x -= pipe_velocity
        bottom.x -= pipe_velocity

        pygame.draw.rect(screen, GREEN, top)
        pygame.draw.rect(screen, GREEN, bottom)

        # Kolizja
        bird_rect = pygame.Rect(bird_x - bird_radius, bird_y - bird_radius,
                                bird_radius*2, bird_radius*2)

        if bird_rect.colliderect(top) or bird_rect.colliderect(bottom):
            running = False

        if top.x + pipe_width > 0:
            new_pipes.append((top, bottom))
        else:
            score += 1

    pipes = new_pipes

    # Dodawanie nowych rur
    if len(pipes) == 0 or pipes[-1][0].x < WIDTH - 200:
        pipes.append(create_pipe())

    # Kolizja z ziemią / sufitem
    if bird_y > HEIGHT or bird_y < 0:
        running = False

    # Wynik
    draw_text(f"Score: {score}", 10, 10)

    pygame.display.update()
    clock.tick(60)

# Game Over
screen.fill(BLUE)
draw_text("GAME OVER", WIDTH//2 - 100, HEIGHT//2 - 20)
draw_text(f"Score: {score}", WIDTH//2 - 60, HEIGHT//2 + 20)
pygame.display.update()
pygame.time.wait(3000)

pygame.quit()         