import pygame
import random
import os

pygame.init()

WIDTH = 600
HEIGHT = 400
BLOCK = 20

WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

# ================= LEADERBOARD =================
FILE = "leaderboard.txt"

def load_scores():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        scores = [int(x.strip()) for x in f.readlines()]

    return sorted(scores, reverse=True)

def save_score(score):
    scores = load_scores()
    scores.append(score)
    scores = sorted(scores, reverse=True)[:5]  # top 5
    with open(FILE, "w") as f:
        for s in scores:
            f.write(str(s) + "\n")

    

# ================= UTIL =================
def draw_text(text, x, y):
    img = font.render(text, True, WHITE)
    screen.blit(img, (x, y))

def generate_food(snake):
    while True:
        x = random.randrange(0, WIDTH, BLOCK)
        y = random.randrange(0, HEIGHT, BLOCK)
        if (x, y) not in snake:
            return (x, y)

# ================= MENU =================
def menu():
    while True:
        screen.fill(BLACK)
        draw_text("SNAKE GAME", WIDTH//2 - 100, 50)
        draw_text("1. Start Game", WIDTH//2 - 100, 120)
        draw_text("2. Leaderboard", WIDTH//2 - 100, 160)
        draw_text("3. Exit", WIDTH//2 - 100, 200)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    main()
                elif event.key == pygame.K_2:
                    show_leaderboard()
                elif event.key == pygame.K_3:
                    pygame.quit()
                    quit()

# ================= LEADERBOARD VIEW =================
def show_leaderboard():
    scores = load_scores()

    while True:
        screen.fill(BLACK)
        draw_text("LEADERBOARD", WIDTH//2 - 120, 50)

        if not scores:
            draw_text("No scores yet", WIDTH//2 - 100, 150)
        else:
            for i, s in enumerate(scores):
                draw_text(f"{i+1}. {s}", WIDTH//2 - 50, 120 + i*30)

        draw_text("Press B to go back", WIDTH//2 - 130, 320)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_b:
                    return

# ================= GAME OVER =================
def game_over(score):
    save_score(score)

    while True:
        screen.fill(BLACK)
        draw_text("GAME OVER", WIDTH//2 - 90, 120)
        draw_text(f"Score: {score}", WIDTH//2 - 70, 160)
        draw_text("R = Restart", WIDTH//2 - 70, 220)
        draw_text("M = Menu", WIDTH//2 - 70, 260)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    main()
                if event.key == pygame.K_m:
                    return

# ================= MAIN GAME =================
def main():
    snake = [(100, 100), (80, 100), (60, 100)]
    dx = BLOCK
    dy = 0

    food = generate_food(snake)
    score = 0
    running = True

    while running:
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and dy != BLOCK:
                    dx, dy = 0, -BLOCK
                elif event.key == pygame.K_DOWN and dy != -BLOCK:
                    dx, dy = 0, BLOCK
                elif event.key == pygame.K_LEFT and dx != BLOCK:
                    dx, dy = -BLOCK, 0
                elif event.key == pygame.K_RIGHT and dx != -BLOCK:
                    dx, dy = BLOCK, 0

        new_head = (snake[0][0] + dx, snake[0][1] + dy)

        # Tabrak
        if (new_head[0] < 0 or new_head[0] >= WIDTH or
            new_head[1] < 0 or new_head[1] >= HEIGHT or
            new_head in snake):
            running = False

        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            food = generate_food(snake)
        else:
            snake.pop()

        pygame.draw.rect(screen, RED, (food[0], food[1], BLOCK, BLOCK))

        for part in snake:
            pygame.draw.rect(screen, GREEN, (part[0], part[1], BLOCK, BLOCK))

        draw_text("Score: " + str(score), 10, 10)

        pygame.display.update()
        clock.tick(7 + score)

    game_over(score)

# ================= START =================
menu()