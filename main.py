#//// Imports ////#


import pygame
import random
import math


#//// Setup ////#


pygame.init() # Initializes the pygame display module.

da_fps = pygame.time.Clock() # Chiefly used to set the FPS limit.

screen_width = 1280
screen_height = 720

da_main_screen = pygame.display.set_mode((screen_width, screen_height)) # Setting the screen size (4:3 in this case).

pygame.display.set_caption("Space Invaders") # Basically setting the title of the display window.

da_game_font = pygame.font.Font("16020_FUTURAM.ttf", 23) # I have already preinstalled the "Futuram" font.
# If someone wants the same font - then pls download from somewhere :3 (Preferably .ttf type)

game_over_font = pygame.font.Font("16020_FUTURAM.ttf", 60) # Specifying the font for the game over.


#//// Game Functionality + Variables ////#


#---- Player Setup ----#

player_sprite = pygame.image.load("SpriteData/SpaceShip Sprite.png") # I already have a Spaceship image preinstalled!!
# Pls don't forget don't forget to download a new image if the current one won't work :3

player_x = 640

player_y = 510

player_x_speed_score = 0 # By default, is 0. Will incrementally increase as the player gains more score.

player_x_change = 0

#---- Enemy Setup ----#

number_of_the_inv = 15 # "inv" - invaders for short. Will be used for the "in range" loop.

invader_x = [] # This and the variable below will determine the starting position of the invaders.

invader_y = []

invader_x_change = [] # Speaks for itself.

invader_y_change = []

invader_images = [] # Responsible for the sprites of the invaders.


for i in range(number_of_the_inv): # This loop is responsible for setting the initial position of the enemies, and change in directions.

    da_enemy_sprite_not_scaled = pygame.image.load("SpriteData/Enemy Sprite.jpg")

    da_enemy_sprite_scaled = pygame.transform.scale(da_enemy_sprite_not_scaled, (40, 40)) # Adjusting the size of the invader's sprite.

    invader_images.append(da_enemy_sprite_scaled)

    invader_x.append(random.randint(70, 1160)) # Setting a random x position for the invader.

    # Don't set the "b" above the resolution of the screen. Otherwise, terrible things might happen...

    invader_y.append(random.randint(10, 310))

    invader_x_change.append(1.2) # So that the invaders would gradually go towards the player if not shot down.

    invader_y_change.append(40) # Same here.

#---- Bullet Setup ----#

bullet_sprite = pygame.image.load("SpriteData/bullet sprite.png")

bullet_sprite_scaled = pygame.transform.scale(bullet_sprite, (40, 40)) # Adjusting the size of the bullet's sprite.

bullet_x_initial = 0 # I.e., the bullet will not be visible to the player if he won't press the shoot button.

bullet_y_initial = 620

bullet_x_change = 0

bullet_y_change = 3 # In other words, the speed of the bullet.

bullet_state = "rest" # There are two states of the bullet: "fire", and "rest":

# "rest" - the bullet's not moving.

# "fire" - the bullet is moving.

# In its default form, I want the bullet to "rest" up until the player starts pressing the "shoot" button.

#---- Score Variables ----#

total_score = 0
score_x_pos = 5
score_y_pos = 5

#---- Display Functions ----#

def score_text(x, y) -> None: # Responsible for displaying the score to the player.

    score_txt = da_game_font.render(f"Score: {total_score}", True, (50, 196, 86)) # To draw text on a new Surface.

    da_main_screen.blit(score_txt, (x, y)) # To display the text.

#----#

def game_over_text() -> None: # Responsible for displaying the Game Over text when the player loses. I'm cheering for them tho <3

    game_over_txt = da_game_font.render("Game Over", True, (50, 196, 86))

    da_main_screen.blit(game_over_txt, (640, 340)) # Drawing the text in the middle of the screen.

#----#

def player(x, y) -> None:  # Will draw the player on the screen.

    pygame.transform.scale(player_sprite, (35, 35)) # In order to adjust the resolution of the player's sprite.

    da_main_screen.blit(player_sprite, (x, y))

#----#

def enemy(x, y, da_index) -> None:  # Will draw the enemy on the screen

    da_main_screen.blit(invader_images[da_index], (x, y))

#----#

def bullet(x, y) -> None: # Will draw the bullet and make it... shoot?

    global bullet_state # In order to modify the bullet's state to "fire".

    da_main_screen.blit(bullet_sprite_scaled, (x, y))

    bullet_state = "fire"

#----#

def collision_detection(x1, x2, y1, y2) -> bool: # Speaks for itself.

    da_distance = math.sqrt((math.pow(x1 - x2, 2) + math.pow(y1 - y2, 2))) # Calculating the distance.

    if da_distance <= 40:

        return True

    else:

        return False


#//// Main Game Loop ////#


game_loop = True

while game_loop:

    da_main_screen.fill((0, 0, 0))  # RGB part.

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            game_loop = False

    #//// Rendering The Main Game ////#

    #---- Controlling The Player's Movement ----#

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT: # If the player preses left on their keyboard.

                player_x_change = -2.5

            if event.key == pygame.K_RIGHT: # If the player preses right on their keyboard.

                player_x_change = 2.5

            if event.key == pygame.K_SPACE: # If the player presses space on their keyboard to shoot.

                # If the player presses space - then changing the direction of the bullet.

                if bullet_state == "rest":

                    bullet_x_initial = player_x + 90 # Changing the "x" of the bullet to match player's x position.

                    # Adding 90 to player's coordinates to account for the sprite size differences.

                    # This is to create the effect that the bullet "came out of" the player's spaceship.

                    bullet(bullet_x_initial, bullet_y_initial)

        if event.type == pygame.KEYUP:

            player_x_change = 0


    #---- Changing The Player's position ----#

    player_x += player_x_change # By adding the earlier-calculated player_x_change to the default player_x's speed.

    for i in range(number_of_the_inv): # Responsible for the movement of the enemies.

        invader_x[i] += invader_x_change[i]

        #---- Bullet Movement ----#

    if bullet_y_initial <= 0: # In other words, if the bullet is out of bounce.

        bullet_y_initial = 620 # Then resting it to a starting position.

        bullet_state = "rest" # As well as its state.

    if bullet_state == "fire":

        bullet(bullet_x_initial, bullet_y_initial)

        bullet_y_initial -= bullet_y_change

        #---- Movement Of the Enemies ----#

    for i in range(number_of_the_inv):

        #---- Game over sequence ----#

        if invader_y[i] >= 480: # If any of the invaders is really close to the player on the Y axis.

            if abs(player_x - invader_x[i]) <= 75:

                for j in range(number_of_the_inv):

                    invader_y[j] = 2000 # Placing the enemy off-screen.

            game_over_text()  # Initiating game over sequence.

            break # Breaking out of the loop as to not cause the game over sequence to repeat a lot of times.

        if invader_x[i] >= 1240 or invader_x[i] <= 0: # In case the enemy hits the wall.

            invader_x_change[i] *= -1 # Gradually "Speeding up" The enemies.

            invader_y[i] += invader_y_change[i]


        #---- Collision Detection ----#

        da_collision = collision_detection(bullet_x_initial, invader_x[i], bullet_y_initial, invader_y[i])

        if da_collision: # In other words, if the bullet hits the enemy.

            total_score += 1 # Increasing the score by 1.

            bullet_y_initial = 620 # Returning the bullet to its original position.

            bullet_state = "rest"

            invader_x[i] = random.randint(500, 1100)

            invader_y[i] = random.randint(120, 340)

            invader_x_change[i] *= -1

        enemy(invader_x[i], invader_y[i], i) # rSpawning another invader shortly after generating his coordinates.

    #---- Restricting The Movement Of The Ship ----#

    if player_x <= -53:

        player_x = -53

    elif player_x >= 1109:

        player_x = 1109

    #---- Spawning Stuff ----#

    player(player_x, player_y)

    score_text(score_x_pos, score_y_pos)

    da_fps.tick(140)  # Limiting the game to 140 fps.

    pygame.display.flip()  # Using to update portions of the screen or the entire screen.

# Yuipeeeee :3
