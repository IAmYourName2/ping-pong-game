# Ping Pong - by Ngeap Bunkheng
# Red: W and S. Blue: arrow up and arrow down.
# First to 5 points wins. The score is shown at the top of the window.

# get everything from pygame (window, keys, drawing...)
from pygame import *
# choice() picks a random item from a list
from random import choice

# open a window 700 wide and 500 tall
window = display.set_mode((700, 500))

# Rect(x, y, width, height) makes a box
# x = from the left, y = from the top (y gets bigger going DOWN)
red = Rect(30, 200, 20, 100)    # red racket on the left
blue = Rect(650, 200, 20, 100)  # blue racket on the right
ball = Rect(340, 240, 20, 20)   # ball in the middle

# ball speed: picks -4 or 4 at random
# speed_x: minus = goes left, plus = goes right
# speed_y: minus = goes up, plus = goes down
speed_x = choice([-4, 4])
speed_y = choice([-4, 4])

# points for each player
red_score = 0
blue_score = 0

clock = time.Clock()  # keeps the game at the same speed
game = True           # False = close the game
finish = False        # True = someone won, stop moving

# this loop runs 60 times every second
while game:
    # if you click the X, close the game
    for e in event.get():
        if e.type == QUIT:
            game = False

    # only play if nobody has won yet
    if not finish:
        # check which keys are pressed
        keys = key.get_pressed()

        # red racket: W = up, S = down
        if keys[K_w]:
            red.y -= 6
        if keys[K_s]:
            red.y += 6

        # blue racket: arrow up = up, arrow down = down
        if keys[K_UP]:
            blue.y -= 6
        if keys[K_DOWN]:
            blue.y += 6

        # move the ball a little bit every time
        ball.x += speed_x
        ball.y += speed_y

        # if the ball hits the top or bottom, bounce
        # (*= -1 flips the number: 4 becomes -4)
        if ball.y < 0 or ball.y > 480:
            speed_y *= -1

        # if the ball hits a racket, bounce back
        # (the speed check stops the ball getting stuck in the racket)
        #colliderect If the ball is touching the red racket, and the ball is moving left, flip its direction so it bounces back.
        if ball.colliderect(red) and speed_x < 0:
            speed_x *= -1
        if ball.colliderect(blue) and speed_x > 0:
            speed_x *= -1

        # ball went past the left side: red missed, blue gets a point
        if ball.x < 0:
            blue_score += 1
            ball.x = 340  # put the ball back in the middle
            ball.y = 240

        # ball went past the right side: blue missed, red gets a point
        if ball.x > 700:
            red_score += 1
            ball.x = 340  # put the ball back in the middle
            ball.y = 240

        # show the score in the window title
        # str() turns a number into text
        #set_caption writes text in the title bar at the top of the window, and I use it to show the score
        display.set_caption("Red " + str(red_score) + " : " + str(blue_score) + " Blue")

        # first to 5 points wins, then the game stops
        if red_score == 5:
            finish = True
            display.set_caption("RED WINS!")
        if blue_score == 5:
            finish = True
            display.set_caption("BLUE WINS!")

        # draw everything
        window.fill((200, 255, 255))                  # light blue background
        draw.rect(window, (230, 70, 70), red)         # red racket
        draw.rect(window, (60, 110, 230), blue)       # blue racket
        draw.rect(window, (255, 180, 0), ball)        # yellow ball

    # show the new picture on the screen
    display.update()
    # wait so it runs 60 times a second
    clock.tick(60)
