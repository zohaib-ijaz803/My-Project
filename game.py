import pygame
from pygame.locals import *
import random

pygame.init()


red = (255, 0, 0)
blue = (51, 153, 255)
grey = (192, 192, 192)
yellow = (255, 255, 0)


win_width = 600
win_height = 400

window = pygame.display.set_mode((win_width, win_height))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

snake = 10
snake_speed = 7

font_style = pygame.font.SysFont("calibri", 26)
score_font = pygame.font.SysFont("comicsansms", 30)


def user_score(score):
    value = score_font.render("Score: " + str(score), True, red)
    window.blit(value, (10, 10))


def game_snake(snake, snake_list):
    for x in snake_list:
        pygame.draw.rect(window, grey, [x[0], x[1], snake, snake])


def message(msg):
    mesg = font_style.render(msg, True, red)
    window.blit(mesg, (60, 170))


def game_loop():

    game_over = False
    game_close = False
    paused = False

    x1 = win_width / 2
    y1 = win_height / 2

    x1_change = 0
    y1_change = 0

    snake_list = []
    snake_length = 1

    foodx = round(random.randrange(0, win_width - snake) / 10.0) * 10.0
    foody = round(random.randrange(0, win_height - snake) / 10.0) * 10.0

    while not game_over:

        while game_close:

            window.fill(blue)
            message("You Lost! P=Play Again   Q=Quit")
            user_score(snake_length - 1)
            pygame.display.update()

            for event in pygame.event.get():

                if event.type == QUIT:
                    game_over = True
                    game_close = False

                if event.type == KEYDOWN:

                    if event.key == K_q:
                        game_over = True
                        game_close = False

                    if event.key == K_p:
                        game_loop()

        for event in pygame.event.get():

            if event.type == QUIT:
                game_over = True

            if event.type == KEYDOWN:

                if event.key == K_s:
                    paused = True

                elif event.key == K_r:
                    paused = False

                elif event.key == K_LEFT:
                    x1_change = -snake
                    y1_change = 0

                elif event.key == K_RIGHT:
                    x1_change = snake
                    y1_change = 0

                elif event.key == K_UP:
                    x1_change = 0
                    y1_change = -snake

                elif event.key == K_DOWN:
                    x1_change = 0
                    y1_change = snake

        if paused:
            window.fill(blue)
            message("Game Paused (Press R)")
            pygame.display.update()
            clock.tick(5)
            continue

        x1 += x1_change
        y1 += y1_change

        if x1 >= win_width or x1 < 0 or y1 >= win_height or y1 < 0:
            game_close = True

        window.fill(blue)

        pygame.draw.rect(window, yellow, [foodx, foody, snake, snake])

        snake_head = []
        snake_head.append(x1)
        snake_head.append(y1)

        snake_list.append(snake_head)

        if len(snake_list) > snake_length:
            del snake_list[0]

        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True

        game_snake(snake, snake_list)
        user_score(snake_length - 1)

        pygame.display.update()

        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, win_width - snake) / 10.0) * 10.0
            foody = round(random.randrange(0, win_height - snake) / 10.0) * 10.0
            snake_length += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()


game_loop()