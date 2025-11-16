import random

import pygame
from pygame.constants import QUIT, K_DOWN, K_UP, K_LEFT, K_RIGHT

pygame.init()

FPS = pygame.time.Clock()

HEIGHT = 800
WIDTH = 1200

FONT = pygame.font.SysFont('Verdana', 20)

COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_BLUE = (0, 0, 255)
COLOR_GOLD = (255, 215, 0)

bg = pygame.transform.scale(pygame.image.load('background.png'), (WIDTH, HEIGHT))
bg_X1 = 0
bg_X2 = bg.get_width()
bg_move = 3

main_display = pygame.display.set_mode((WIDTH, HEIGHT))

player_size = (20 ,20)
player = pygame.image.load('player.png').convert_alpha() #pygame.Surface(player_size)
# player.fill(COLOR_BLACK)
player_rect = player.get_rect()
player_rect.center = (WIDTH // 2, HEIGHT // 2) # Игрок появляется по середине
# player_speed = [1, 1]
player_move_down = [0, 4]
player_move_right = [4, 0]
player_move_up = [0, -4]
player_move_left = [-4, 0]

def create_enemy():
    enemy_size = (30, 30)
    enemy = pygame.image.load('enemy.png').convert_alpha()
    screen_sections = WIDTH // 8  # Разделяем экран на 6 частей по горизонтали
    section_num = random.randint(2, 7)  # Генерируем номер секции от 2 до 5
    mid_x = section_num * screen_sections  # Координата x центра секции
    mid_y = random.randint(HEIGHT // 4, 3 * HEIGHT // 4)  # Генерируем координату y в пределах средней части экрана
    enemy_rect = pygame.Rect(WIDTH, mid_y, *enemy_size)  # Начальная координата x - правый край экрана
    enemy_move = [-8, 0]  # Движение влево
    return [enemy, enemy_rect, enemy_move]

def create_bonus():
    bonus_size = (20, 20)
    bonus = pygame.image.load('bonus.png').convert_alpha()
    mid_x = random.randint(0, WIDTH - bonus_size[0])  # Генерируем координату x в пределах всей ширины экрана
    screen_sections = HEIGHT // 4  # Разделяем экран на 4 части по вертикали
    mid_y = random.randint(screen_sections, screen_sections * 2)  # Генерируем координату y в пределах 2 части экрана
    bonus_rect = pygame.Rect(mid_x, mid_y, *bonus_size)  # Координаты объекта "bonus"
    bonus_move = [0, 2]  # Движение вниз
    return [bonus, bonus_rect, bonus_move]


CREATE_ENEMY = pygame.USEREVENT + 1
pygame.time.set_timer(CREATE_ENEMY, 1500)
CREATE_BONUS = pygame.USEREVENT + 2
pygame.time.set_timer(CREATE_BONUS, 999)

enemies = []
bonuses = []

score = 0

playing = True

while playing:
    FPS.tick(120)
    for event in pygame.event.get():
        if event.type == QUIT:
            playing = False
        if event.type == CREATE_ENEMY:
           enemies.append(create_enemy())
        if event.type == CREATE_BONUS:
           if random.randint(0, 100) < 20:  # 20% шанс выпадения bonus
               bonuses.append(create_bonus())

    #main_display.fill(COLOR_BLACK)
    bg_X1 -= bg_move
    bg_X2 -= bg_move

    if bg_X1 < -bg.get_width():
        bg_X1 = bg.get_width()

    if bg_X2 < -bg.get_width():
        bg_X2 = bg.get_width()

    main_display.blit(bg, (bg_X1, 0))
    main_display.blit(bg, (bg_X2, 0))

    keys = pygame.key.get_pressed()

    if keys[K_DOWN] and player_rect.bottom < HEIGHT:
        player_rect = player_rect.move(player_move_down)

    if keys[K_RIGHT] and player_rect.right < WIDTH:
        player_rect = player_rect.move(player_move_right)
    
    if keys[K_UP] and player_rect.top > 0:
        player_rect = player_rect.move(player_move_up)

    if keys[K_LEFT] and player_rect.left > 0:
        player_rect = player_rect.move(player_move_left)

    for enemy in enemies:
        enemy[1] = enemy[1].move(enemy[2])
        main_display.blit(enemy[0], enemy[1])

        if player_rect.colliderect(enemy[1]):
            playing = False
            #print("Boom")

    for bonus in bonuses:
        bonus[1] = bonus[1].move(bonus[2])
        main_display.blit(bonus[0], bonus[1])

        if player_rect.colliderect(bonus[1]):
            score += 1
            bonuses.pop(bonuses.index(bonus))
            #print("Yep")

    main_display.blit(FONT.render(str(score), True, COLOR_BLACK), (WIDTH-50, 20))
    main_display.blit(player, player_rect)
    
    pygame.display.flip()

    for enemy in enemies:
        if enemy[1].left < 0:
            enemies.pop(enemies.index(enemy))
        
    for bonus in bonuses:
        if bonus[1].top > HEIGHT:
            bonuses.pop(bonuses.index(bonus))