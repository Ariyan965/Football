import pygame
import sys
import random
import math

# Pygame initialization
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ফুটবল গেম")

# Colors
GREEN = (0, 128, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 20, 60)
BLUE = (30, 144, 255)

# Game variables
player_pos = [WIDTH // 4, HEIGHT // 2]
ball_pos = [WIDTH // 2, HEIGHT // 2]
ball_radius = 15
player_radius = 20
player_speed = 5
ball_speed = [0, 0]
goal_pos = (WIDTH - 50, HEIGHT // 2 - 70)
goal_size = (20, 140)
score = 0
game_time = 60  # seconds
start_time = pygame.time.get_ticks()

# Load images
try:
    player_img = pygame.Surface((player_radius*2, player_radius*2), pygame.SRCALPHA)
    pygame.draw.circle(player_img, BLUE, (player_radius, player_radius), player_radius)
    
    ball_img = pygame.Surface((ball_radius*2, ball_radius*2), pygame.SRCALPHA)
    pygame.draw.circle(ball_img, WHITE, (ball_radius, ball_radius), ball_radius)
    pygame.draw.circle(ball_img, BLACK, (ball_radius, ball_radius), ball_radius, 2)
    
    goal_img = pygame.Surface(goal_size, pygame.SRCALPHA)
    pygame.draw.rect(goal_img, RED, (0, 0, goal_size[0], goal_size[1]))
except:
    print("ইমেজ লোড করতে সমস্যা হয়েছে")

# Font
font = pygame.font.SysFont("kalpurush", 32)
big_font = pygame.font.SysFont("kalpurush", 64)

def reset_ball():
    return [WIDTH // 2, HEIGHT // 2], [0, 0]

def draw_field():
    # Draw grass
    screen.fill(GREEN)
    
    # Draw center line
    pygame.draw.line(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 2)
    
    # Draw center circle
    pygame.draw.circle(screen, WHITE, (WIDTH // 2, HEIGHT // 2), 70, 2)
    
    # Draw goal box
    pygame.draw.rect(screen, WHITE, (WIDTH - 50, HEIGHT // 2 - 70, 50, 140), 2)
    
    # Draw goal
    pygame.draw.rect(screen, RED, (WIDTH - 50, HEIGHT // 2 - 70, goal_size[0], goal_size[1]))

def main_game():
    global player_pos, ball_pos, ball_speed, score, game_time, start_time
    
    clock = pygame.time.Clock()
    
    running = True
    while running:
        current_time = pygame.time.get_ticks()
        elapsed_time = (current_time - start_time) // 1000
        remaining_time = max(0, game_time - elapsed_time)
        
        if remaining_time <= 0:
            show_game_over()
            return
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        # Player movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] and player_pos[1] > player_radius:
            player_pos[1] -= player_speed
        if keys[pygame.K_DOWN] and player_pos[1] < HEIGHT - player_radius:
            player_pos[1] += player_speed
        if keys[pygame.K_LEFT] and player_pos[0] > player_radius:
            player_pos[0] -= player_speed
        if keys[pygame.K_RIGHT] and player_pos[0] < WIDTH - player_radius:
            player_pos[0] += player_speed
        
        # Ball movement
        ball_pos[0] += ball_speed[0]
        ball_pos[1] += ball_speed[1]
        
        # Ball friction
        ball_speed[0] *= 0.98
        ball_speed[1] *= 0.98
        
        # Ball boundary collision
        if ball_pos[0] - ball_radius < 0:
            ball_pos[0] = ball_radius
            ball_speed[0] = -ball_speed[0] * 0.8
        if ball_pos[0] + ball_radius > WIDTH:
            ball_pos[0] = WIDTH - ball_radius
            ball_speed[0] = -ball_speed[0] * 0.8
        if ball_pos[1] - ball_radius < 0:
            ball_pos[1] = ball_radius
            ball_speed[1] = -ball_speed[1] * 0.8
        if ball_pos[1] + ball_radius > HEIGHT:
            ball_pos[1] = HEIGHT - ball_radius
            ball_speed[1] = -ball_speed[1] * 0.8
        
        # Player-ball collision
        distance = math.sqrt((player_pos[0] - ball_pos[0])**2 + (player_pos[1] - ball_pos[1])**2)
        if distance < player_radius + ball_radius:
            angle = math.atan2(ball_pos[1] - player_pos[1], ball_pos[0] - player_pos[0])
            ball_speed[0] = math.cos(angle) * 10
            ball_speed[1] = math.sin(angle) * 10
        
        # Goal collision
        if (ball_pos[0] + ball_radius > WIDTH - 50 and 
            ball_pos[1] > HEIGHT // 2 - 70 and 
            ball_pos[1] < HEIGHT // 2 + 70):
            score += 1
            ball_pos, ball_speed = reset_ball()
        
        # Draw everything
        draw_field()
        
        # Draw player
        screen.blit(player_img, (player_pos[0] - player_radius, player_pos[1] - player_radius))
        
        # Draw ball
        screen.blit(ball_img, (ball_pos[0] - ball_radius, ball_pos[1] - ball_radius))
        
        # Draw score
        score_text = font.render(f"স্কোর: {score}", True, WHITE)
        screen.blit(score_text, (20, 20))
        
        # Draw time
        time_text = font.render(f"সময়: {remaining_time} সেকেন্ড", True, WHITE)
        screen.blit(time_text, (WIDTH - 250, 20))
        
        pygame.display.flip()
        clock.tick(60)

def show_game_over():
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    screen.blit(overlay, (0, 0))
    
    game_over_text = big_font.render("গেম শেষ!", True, WHITE)
    score_text = font.render(f"আপনার স্কোর: {score}", True, WHITE)
    restart_text = font.render("আবার খেলতে স্পেস বাটন টিপুন", True, WHITE)
    quit_text = font.render("বের হতে ESC বাটন টিপুন", True, WHITE)
    
    screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 100))
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 2))
    screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 60))
    screen.blit(quit_text, (WIDTH // 2 - quit_text.get_width() // 2, HEIGHT // 2 + 100))
    
    pygame.display.flip()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    waiting = False
                    reset_game()
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

def reset_game():
    global player_pos, ball_pos, ball_speed, score, start_time
    player_pos = [WIDTH // 4, HEIGHT // 2]
    ball_pos, ball_speed = reset_ball()
    score = 0
    start_time = pygame.time.get_ticks()
    main_game()

# Start the game
main_game()