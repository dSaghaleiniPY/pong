# Example file showing a basic pygame "game loop"
import pygame
pygame.init()

# configuration
SCREEN_HEIGHT = 600
SCREEN_WIDTH = 900
PADDLE_WIDTH = 8
PADDLE_HEIGHT = 90
PADDLE_SPEED = 3
COMPUTER_SPEED = 2.3

SCREEN_COLOR = "black"
GAME_COLOR = "#dfdddd"
SCORE_FONT = pygame.font.SysFont("Arial", int(SCREEN_HEIGHT / 9))

TITLE_IMAGE = pygame.image.load("title.png")
MULTIPLAYER_IMAGE = pygame.image.load("multiplayer.png")
COMPUTER_IMAGE = pygame.image.load("computer.png")
TROPHY_IMAGE = pygame.image.load("trophy.png")
PLAYER1_WIN_IMAGE = pygame.image.load("player_1_win.png")
PLAYER2_WIN_IMAGE = pygame.image.load("player_2_win.png")

paddle1_y = SCREEN_HEIGHT / 2
paddle2_y = SCREEN_HEIGHT / 2
ball_x = SCREEN_WIDTH / 2
ball_x_speed = 3.2
ball_y_speed = 3.2
ball_y = SCREEN_HEIGHT / 2
score_1 = 0
score_2 = 0
game_still_going = False
computer_mode = False
paused = False

# pygame setup
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            # if paused is true, it becomes not true which is false
            # if paused is false, it becomes not false which is true
            paused = not paused
    
    if game_still_going and not paused:
        # move paddles
        pressed_keys = pygame.key.get_pressed()
        if pressed_keys[pygame.K_w] and paddle1_y >= PADDLE_HEIGHT/2:
            paddle1_y = paddle1_y - PADDLE_SPEED
        if pressed_keys[pygame.K_s] and paddle1_y <= SCREEN_HEIGHT - PADDLE_HEIGHT/2:
            paddle1_y = paddle1_y + PADDLE_SPEED
        if computer_mode:
            # computer stuff
            if paddle2_y > ball_y and paddle2_y >= PADDLE_HEIGHT/2:
                paddle2_y = paddle2_y - COMPUTER_SPEED
            if paddle2_y < ball_y and paddle2_y <= SCREEN_HEIGHT - PADDLE_HEIGHT/2:
                paddle2_y = paddle2_y + COMPUTER_SPEED
        else:
            # player mode
            if pressed_keys[pygame.K_UP] and paddle2_y >= PADDLE_HEIGHT/2:
                paddle2_y = paddle2_y - PADDLE_SPEED
            if pressed_keys[pygame.K_DOWN] and paddle2_y <= SCREEN_HEIGHT - PADDLE_HEIGHT/2:
                paddle2_y = paddle2_y + PADDLE_SPEED
        # move ball x
        ball_x = ball_x + ball_x_speed
        if ball_x >= SCREEN_WIDTH - PADDLE_HEIGHT/4 - PADDLE_WIDTH * 3 and (
            ball_y >= paddle2_y - PADDLE_HEIGHT / 2 and
            ball_y <= paddle2_y + PADDLE_HEIGHT / 2
        ):
            ball_x_speed = -ball_x_speed
            ball_x = SCREEN_WIDTH - PADDLE_HEIGHT/4 - PADDLE_WIDTH * 3 - 1
        if ball_x <= PADDLE_HEIGHT/4 + PADDLE_WIDTH * 2 and (
            ball_y >= paddle1_y - PADDLE_HEIGHT / 2 and
            ball_y <= paddle1_y + PADDLE_HEIGHT / 2
        ):
            ball_x_speed = -ball_x_speed
            ball_x = PADDLE_HEIGHT/4 + PADDLE_WIDTH * 2 + 1
        # teleport to the center if the ball goes off screen
        if ball_x >= SCREEN_WIDTH + PADDLE_HEIGHT/4:
            ball_x = SCREEN_WIDTH/2
            ball_y = SCREEN_HEIGHT/2
            score_1 = score_1 + 1
            if score_1 == 10:
                game_still_going = False
        if ball_x <= -PADDLE_HEIGHT/4:
            ball_x = SCREEN_WIDTH/2
            ball_y = SCREEN_HEIGHT/2
            score_2 = score_2 + 1
            if score_2 == 10:
                game_still_going = False
        # move ball y
        ball_y = ball_y + ball_y_speed
        if ball_y >= SCREEN_HEIGHT - PADDLE_HEIGHT/4:
            ball_y_speed = -ball_y_speed
        if ball_y <= PADDLE_HEIGHT/4:
            ball_y_speed = -ball_y_speed
    # fill the screen with a color to wipe away anything from last frame
    screen.fill(SCREEN_COLOR)

    # RENDER YOUR GAME HERE
    if game_still_going:
        pygame.draw.line(screen, GAME_COLOR, (SCREEN_WIDTH / 2, 0), (SCREEN_WIDTH / 2, SCREEN_HEIGHT), width=5)
        pygame.draw.rect(screen, GAME_COLOR, (
            PADDLE_WIDTH * 2,
            paddle1_y - PADDLE_HEIGHT / 2,
            PADDLE_WIDTH,
            PADDLE_HEIGHT
        ))

        pygame.draw.rect(screen, GAME_COLOR, (
            SCREEN_WIDTH - PADDLE_WIDTH * 3,
            paddle2_y - PADDLE_HEIGHT / 2,
            PADDLE_WIDTH,
            PADDLE_HEIGHT
        ))

        pygame.draw.circle(screen, GAME_COLOR, (ball_x, ball_y), PADDLE_HEIGHT / 4)

        score1_image = SCORE_FONT.render(f"{score_1}", False, GAME_COLOR)
        screen.blit(score1_image, (15, 5))

        score2_image = SCORE_FONT.render(f"{score_2}", False, GAME_COLOR)
        screen.blit(score2_image, (SCREEN_WIDTH - score2_image.get_width() - 15, 5))
    else:
        mouse_pos = pygame.mouse.get_pos() # [x, y]
        mouse_pressed = pygame.mouse.get_pressed() # [button1, button2, button3]

        top_text_image = TITLE_IMAGE
        if score_1 >= 10:
            top_text_image = PLAYER1_WIN_IMAGE
        elif score_2 >= 10:
            top_text_image = PLAYER2_WIN_IMAGE
        
        if score_1 >= 10 or score_2 >= 10:
            screen.blit(TROPHY_IMAGE, (
                SCREEN_WIDTH / 2 - TROPHY_IMAGE.get_width() / 2,
                50
            ))

        screen.blit(top_text_image, (
            SCREEN_WIDTH / 2 - top_text_image.get_width() / 2,
            SCREEN_HEIGHT / 2 - top_text_image.get_height() - 35
        ))
        screen.blit(COMPUTER_IMAGE, (
            SCREEN_WIDTH / 2 - COMPUTER_IMAGE.get_width() / 2,
            SCREEN_HEIGHT / 2 - COMPUTER_IMAGE.get_height() / 2 + 18
        ))
        if mouse_pressed[0] and (
            mouse_pos[0] > SCREEN_WIDTH / 2 - COMPUTER_IMAGE.get_width() / 2 and
            mouse_pos[0] < SCREEN_WIDTH / 2 - COMPUTER_IMAGE.get_width() / 2 + COMPUTER_IMAGE.get_width() and
            mouse_pos[1] > SCREEN_HEIGHT / 2 - COMPUTER_IMAGE.get_height() / 2 + 18 and
            mouse_pos[1] < SCREEN_HEIGHT / 2 - COMPUTER_IMAGE.get_height() / 2 + 18 + COMPUTER_IMAGE.get_height()
        ):
            game_still_going = True
            computer_mode = True
            score_2 = 0
            score_1 = 0

        screen.blit(MULTIPLAYER_IMAGE, (
            SCREEN_WIDTH / 2 - MULTIPLAYER_IMAGE.get_width() / 2,
            SCREEN_HEIGHT / 2 - MULTIPLAYER_IMAGE.get_height() / 2 + COMPUTER_IMAGE.get_height() + 60
        ))
        if mouse_pressed[0] and (
            mouse_pos[0] > SCREEN_WIDTH / 2 - MULTIPLAYER_IMAGE.get_width() / 2 and
            mouse_pos[0] < SCREEN_WIDTH / 2 - MULTIPLAYER_IMAGE.get_width() / 2 + MULTIPLAYER_IMAGE.get_width() and
            mouse_pos[1] > SCREEN_HEIGHT / 2 - MULTIPLAYER_IMAGE.get_height() / 2 + COMPUTER_IMAGE.get_height() + 60 and
            mouse_pos[1] < SCREEN_HEIGHT / 2 - MULTIPLAYER_IMAGE.get_height() / 2 + COMPUTER_IMAGE.get_height() + 60 + MULTIPLAYER_IMAGE.get_height()
        ):
            game_still_going = True
            computer_mode = False
            score_1 = 0
            score_2 = 0

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
