# ============================================================
#  PING PONG
#  My graduation project for Python Start 2
#  Ngeap Bunkheng
#
#  How to play:
#    Red player (left):  W = up, S = down
#    Blue player (right): arrow UP = up, arrow DOWN = down
#    If you miss the ball, the other player gets a point.
#    The first player to get 5 points wins.
# ============================================================

# "from pygame import *" brings in everything from pygame,
# so I can write display, sprite, key, font... without "pygame." in front.
from pygame import *

# choice() picks one random item from a list.
# I use it to give the ball a random direction.
from random import choice


# ------------------------------------------------------------
#  THE WINDOW
# ------------------------------------------------------------
win_width = 700     # how wide the window is (in pixels)
win_height = 500    # how tall the window is (in pixels)

# This opens the game window with that size.
window = display.set_mode((win_width, win_height))

# This is the text at the top of the window.
display.set_caption("Ping Pong")

# The background colour. Colours are (red, green, blue),
# each number goes from 0 to 255. (200, 255, 255) is light blue.
back_color = (200, 255, 255)


# ------------------------------------------------------------
#  GAMESPRITE CLASS
#  A class is like a recipe. From this one recipe I can make
#  many objects: both rackets and the ball are made from it.
# ------------------------------------------------------------
class GameSprite(sprite.Sprite):

    # __init__ runs once, when I make a new object.
    # "self" means "this object" (this racket, or this ball).
    def __init__(self, color, width, height, x, y, speed):
        # This line sets up the pygame Sprite part. It always goes first.
        super().__init__()

        # Make a rectangle picture with this width and height,
        # then paint it in one colour.
        self.image = Surface((width, height))
        self.image.fill(color)

        # rect is the invisible box around the picture.
        # It remembers where the object is (x and y)
        # and it is used to check if two things touch.
        self.rect = self.image.get_rect()

        # x = how far from the LEFT side of the window
        # y = how far from the TOP of the window
        # (In pygame, y gets BIGGER when you go DOWN.)
        self.rect.x = x
        self.rect.y = y

        # How many pixels the object moves each frame.
        self.speed = speed

    # reset() draws the object on the window at its x and y.
    # "blit" just means "draw this picture here".
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


# ------------------------------------------------------------
#  PLAYER CLASS (the rackets)
#  Player is made from GameSprite, so it gets everything
#  GameSprite has (image, rect, speed, reset) for free.
#  I only add the part that moves it with the keyboard.
# ------------------------------------------------------------
class Player(GameSprite):

    # Controls for the LEFT racket (red): W and S
    def update_l(self):
        # key.get_pressed() tells me which keys are being held down.
        keys = key.get_pressed()

        # If W is pressed AND the racket is not at the top yet,
        # move it up. (Going up = making y smaller.)
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed

        # If S is pressed AND the racket is not at the bottom yet,
        # move it down. (Going down = making y bigger.)
        # 105 = racket height (100) + a small gap (5),
        # so the racket stops before it leaves the window.
        if keys[K_s] and self.rect.y < win_height - 105:
            self.rect.y += self.speed

    # Controls for the RIGHT racket (blue): arrow up and arrow down.
    # It works the same way as update_l, just with other keys.
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 105:
            self.rect.y += self.speed


# ------------------------------------------------------------
#  MAKING THE OBJECTS
#  The numbers are: (colour, width, height, x, y, speed)
# ------------------------------------------------------------
racket1 = Player((230, 70, 70), 20, 100, 30, 200, 6)    # red racket on the left
racket2 = Player((60, 110, 230), 20, 100, 650, 200, 6)  # blue racket on the right
ball = GameSprite((255, 180, 0), 20, 20, 340, 240, 0)   # yellow ball in the middle
# (The ball's own speed is 0 because I move it with speed_x and speed_y below.)


# ------------------------------------------------------------
#  BALL SPEED
#  speed_x = how fast the ball goes left or right
#    positive (4)  -> it goes RIGHT
#    negative (-4) -> it goes LEFT
#  speed_y = how fast the ball goes up or down
#    positive (4)  -> it goes DOWN
#    negative (-4) -> it goes UP
#  choice([-4, 4]) picks -4 or 4 at random,
#  so the ball can start in any of the 4 diagonal directions.
# ------------------------------------------------------------
speed_x = choice([-4, 4])
speed_y = choice([-4, 4])


# ------------------------------------------------------------
#  TEXT AND SCORE
# ------------------------------------------------------------
font.init()                          # turns on pygame's text system
font1 = font.SysFont("Arial", 50)    # big font for the score
font2 = font.SysFont("Arial", 35)    # smaller font for the winner message

score1 = 0       # red player's points
score2 = 0       # blue player's points
max_score = 5    # points needed to win


# ------------------------------------------------------------
#  GAME SETTINGS
# ------------------------------------------------------------
clock = time.Clock()   # a clock that keeps the game at the same speed
FPS = 60               # frames per second: the screen updates 60 times a second

game = True      # True = the window stays open. False = the program ends.
finish = False   # True = someone won, so everything stops moving.


# ------------------------------------------------------------
#  THE GAME LOOP
#  Everything inside "while game:" repeats 60 times every second.
#  Each time it runs is called one "frame".
# ------------------------------------------------------------
while game:

    # Check everything the player did (key presses, mouse clicks...).
    # If they clicked the X to close the window, stop the game.
    for e in event.get():
        if e.type == QUIT:
            game = False

    # Only move things if nobody has won yet.
    if not finish:

        # Paint the whole background again.
        # This rubs out the old picture from the last frame.
        window.fill(back_color)

        # Move the rackets if their keys are pressed.
        racket1.update_l()
        racket2.update_r()

        # ---- MOVE THE BALL ----
        # Every frame, add the speed to the ball's position.
        # "+=" means "add to it". For example:
        # if x is 100 and speed_x is 4, x becomes 104.
        ball.rect.x += speed_x
        ball.rect.y += speed_y

        # ---- BOUNCE OFF THE TOP AND BOTTOM ----
        # y < 0                -> the ball hit the TOP edge
        # y > win_height - 20  -> the ball hit the BOTTOM edge
        #                         (20 is the size of the ball)
        # "*= -1" flips the number: 4 becomes -4, and -4 becomes 4.
        # So the ball changes from going down to going up (or the opposite).
        if ball.rect.y < 0 or ball.rect.y > win_height - 20:
            speed_y *= -1

        # ---- BOUNCE OFF THE RACKETS ----
        # sprite.collide_rect(a, b) is True when a and b touch each other.
        # When the ball touches a racket, flip speed_x so it goes back.
        #
        # Why "and speed_x < 0"?
        # Without it, the ball sometimes got stuck inside the racket:
        # it flipped, was still touching, flipped again, and so on.
        # Now the LEFT racket only bounces the ball if the ball is going
        # LEFT (speed_x < 0), and the RIGHT racket only if it is going
        # RIGHT (speed_x > 0). So it can only bounce once.
        if sprite.collide_rect(racket1, ball) and speed_x < 0:
            speed_x *= -1
        if sprite.collide_rect(racket2, ball) and speed_x > 0:
            speed_x *= -1

        # ---- RED MISSED THE BALL -> BLUE GETS A POINT ----
        # x < 0 means the ball went past the LEFT edge of the window.
        if ball.rect.x < 0:
            score2 += 1                  # blue gets 1 point
            ball.rect.x = 340            # put the ball back in the middle
            ball.rect.y = 240
            speed_x = choice([-4, 4])    # new random direction
            speed_y = choice([-4, 4])

        # ---- BLUE MISSED THE BALL -> RED GETS A POINT ----
        # x > win_width means the ball went past the RIGHT edge.
        if ball.rect.x > win_width:
            score1 += 1                  # red gets 1 point
            ball.rect.x = 340
            ball.rect.y = 240
            speed_x = choice([-4, 4])
            speed_y = choice([-4, 4])

        # ---- SHOW THE SCORE ----
        # font1.render() turns text into a picture so it can be drawn.
        # str() changes a number into text, because you can't
        # join a number and text together with "+".
        # True = smooth edges on the letters. (0, 0, 0) = black.
        score_text = font1.render(str(score1) + " : " + str(score2), True, (0, 0, 0))
        window.blit(score_text, (300, 10))   # draw it at the top middle

        # ---- DRAW EVERYTHING ----
        racket1.reset()
        racket2.reset()
        ball.reset()

        # ---- CHECK FOR A WINNER ----
        # ">=" means "bigger than or equal to".
        # When a player reaches 5 points, set finish = True
        # (this stops the game) and show who won.
        # This goes AFTER drawing the ball, so the text is on top of it.
        if score1 >= max_score:
            finish = True
            win_text = font2.render("RED PLAYER WINS!", True, (230, 70, 70))
            window.blit(win_text, (200, 150))
        if score2 >= max_score:
            finish = True
            win_text = font2.render("BLUE PLAYER WINS!", True, (60, 110, 230))
            window.blit(win_text, (200, 150))

    # Show the new frame on the screen.
    # (Everything is drawn in the background first, then shown all at once.)
    display.update()

    # Wait a tiny bit so the game runs at 60 frames per second
    # on every computer, fast or slow.
    clock.tick(FPS)
