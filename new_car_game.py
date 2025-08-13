import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 500, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racer")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 30)

WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
RED = (200, 0, 0)
BLUE = (0, 0, 200)
WHEEL_COLOR = (20, 20, 20)

LANES = [100, 225, 350]
player_width = 50
player_height = 100
enemy_width = 50
enemy_height = 100

score = 0
game_active = False
enemy_speed = 8
max_speed = 24

player = pygame.Rect(LANES[1], HEIGHT - 120, player_width, player_height)
enemies = []

patterns = [
    [0, 2],
    [1],
    [0, 1],
    [1, 2],
    [0, 2, 1],
]

current_pattern_index = 0

def draw_score():
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

def draw_message(message, size=40, color=WHITE, y_offset=0):
    msg_font = pygame.font.SysFont("arial", size)
    text = msg_font.render(message, True, color)
    rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + y_offset))
    screen.blit(text, rect)

def draw_car(rect, color):
    pygame.draw.rect(screen, color, rect, border_radius=12)
    wheel_radius = 10
    wheel_offset_x = 12
    wheel_offset_y = 5

    wheel_positions = [
        (rect.left + wheel_offset_x, rect.bottom + wheel_offset_y),
        (rect.right - wheel_offset_x, rect.bottom + wheel_offset_y),
        (rect.left + wheel_offset_x, rect.top + wheel_offset_y),
        (rect.right - wheel_offset_x, rect.top + wheel_offset_y),
    ]
    for pos in wheel_positions:
        pygame.draw.circle(screen, WHEEL_COLOR, pos, wheel_radius)

def reset_game():
    global player, enemies, score, game_active, enemy_speed, current_pattern_index
    player.x = LANES[1]
    enemies.clear()
    score = 0
    enemy_speed = 6
    current_pattern_index = 0
    game_active = True
    spawn_pattern(patterns[current_pattern_index])

def spawn_pattern(pattern):
    enemies.clear()
    for i, lane_index in enumerate(pattern):
        x = LANES[lane_index]
        y = -enemy_height - i * (6 * enemy_height)
        enemies.append(pygame.Rect(x, y, enemy_width, enemy_height))

def draw_game():
    screen.fill(GRAY)
    for x in [175, 300]:
        pygame.draw.line(screen, WHITE, (x, 0), (x, HEIGHT), 5)
    draw_car(player, BLUE)
    for enemy in enemies:
        draw_car(enemy, RED)
    draw_score()
    pygame.display.update()

running = True
while running:
    clock.tick(60)
    screen.fill(GRAY)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if not game_active and event.key == pygame.K_SPACE:
                reset_game()
            elif not game_active and event.key == pygame.K_r:
                reset_game()
            elif game_active:
                if event.key == pygame.K_LEFT:
                    idx = LANES.index(player.x)
                    if idx > 0:
                        player.x = LANES[idx - 1]
                elif event.key == pygame.K_RIGHT:
                    idx = LANES.index(player.x)
                    if idx < len(LANES) - 1:
                        player.x = LANES[idx + 1]

    if game_active:
        for enemy in enemies:
            enemy.y += enemy_speed

        enemies = [e for e in enemies if e.y <= HEIGHT]

        if len(enemies) == 0:
            score += 5
            current_pattern_index = (current_pattern_index + 1) % len(patterns)
            enemy_speed = min(enemy_speed + 1, max_speed)
            spawn_pattern(patterns[current_pattern_index])

        for enemy in enemies:
            if player.colliderect(enemy):
                game_active = False

        draw_game()

    else:
        draw_message("CAR RACER", size=50, y_offset=-100)
        draw_message("-By Aditya Sharma", size=25, y_offset=-55)
        if score > 0:
            draw_message(f"Game Over! Score: {score}", size=30, y_offset=-30)
            draw_message("Press Space to Restart", size=25, y_offset=50)
        else:
            draw_message("Press SPACE to Start", size=30, y_offset=-20)
            draw_message("Use LEFT / RIGHT Arrows to move", size=20, y_offset=20)
            draw_message("Avoid Red Cars", size=20, y_offset=50)
        pygame.display.update()

pygame.quit()
sys.exit()
