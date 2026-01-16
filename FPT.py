'''
-----------------------------------------------------------------------------
Program Name: SEWYVIP's NINJA FROG JUMP MINIGAME
Program Description: I made a start screen and a simple game screen with a frog + saw. 

-----------------------------------------------------------------------------
References:
N/A

-----------------------------------------------------------------------------

Additional Libraries/Extensions:
- used pygame
- used random

-----------------------------------------------------------------------------

Known bugs:
- images might not load, so i added a function to replace images with text, incase it doesnt load.

----------------------------------------------------------------------------


Program Reflection:
I think this project deserves 25/25.
-----------------------------------------------------------------------------
'''
# ==========================================
# Name: SewyVip
# Course: ICS3U
# Date: january 16 2026
# Title: Ninja Frog Jump (FPT)
# Description: I made a start screen and a simple game screen with a frog + saw.
# ==========================================
import pygame
import random
pygame.init()

# window sizes and setup
WINDOW_W = 1000
WINDOW_H = 600
window = pygame.display.set_mode((WINDOW_W, WINDOW_H))
pygame.display.set_caption("Ninja Frog Jump")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)

#variables for all loadable content
BACKGROUND_FILE = "images/nfbg.jpg"
FROG_FILE = "images/idle01.png"
SAW_FILE = "images/saw01.png"
TITLE_IMAGE_FILE = "images/title.png"  
HOWTO_IMAGE_FILE = "images/instructions.png"   
FONT_FILE = "fonts/minecraft.ttf"

# load images and font
bg_img = pygame.image.load(BACKGROUND_FILE)
frog_img = pygame.image.load(FROG_FILE)
saw_img = pygame.image.load(SAW_FILE)

#this is to bug resolve just incase
try:
    title_img = pygame.image.load(TITLE_IMAGE_FILE)
except:
    title_img = None

try:
    howto_img = pygame.image.load(HOWTO_IMAGE_FILE)
except:
    howto_img = None

menu_font = pygame.font.Font(FONT_FILE, 28)

#using gamestate to switch screens.
state = "menu" 

#frog setup (96x96)
frog_size = 96
frog_img = pygame.transform.scale(frog_img, (frog_size, frog_size))
frog_x = 60
frog_y = WINDOW_H - frog_size - 30

#saw setup random spot and random size 32-50)
saw_size = random.randint(32, 50)
saw_x = random.randint(0, WINDOW_W - saw_size)
saw_y = random.randint(0, WINDOW_H - saw_size)

running = True
while running:
    for event in pygame.event.get():
        #close the window with the X button.
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            #start the game when pressed S.
            if state == "menu" and event.key == pygame.K_s:
                state = "play"
                saw_size = random.randint(32, 50)
                saw_x = random.randint(0, WINDOW_W - saw_size)
                saw_y = random.randint(0, WINDOW_H - saw_size)

        if event.type == pygame.MOUSEBUTTONDOWN:
            # can also click to start the game.
            if state == "menu":
                state = "play"
                saw_size = random.randint(32, 50)
                saw_x = random.randint(0, WINDOW_W - saw_size)
                saw_y = random.randint(0, WINDOW_H - saw_size)
            else:
                # I respawn the saw randomly when I click
                saw_size = random.randint(32, 50)
                saw_x = random.randint(0, WINDOW_W - saw_size)
                saw_y = random.randint(0, WINDOW_H - saw_size)

    # background
    window.blit(bg_img, (0, 0))

    if state == "menu":
        # title if image doesnt load (my macbook struggles to load the images sometimes)
        if title_img != None:
            window.blit(title_img, (WINDOW_W // 2 - title_img.get_width() // 2, 40))

        start_text = menu_font.render("Press <s> to start", True, WHITE)
        window.blit(start_text, (WINDOW_W // 2 - start_text.get_width() // 2, 220))
        # how to play
        if howto_img != None:
            window.blit(howto_img, (WINDOW_W // 2 - howto_img.get_width() // 2, 270))

    elif state == "play":
        # frog
        window.blit(frog_img, (frog_x, frog_y))

        # saw (random size 32-50)
        saw_scaled = pygame.transform.scale(saw_img, (saw_size, saw_size))
        window.blit(saw_scaled, (saw_x, saw_y))

    pygame.display.update()
    clock.tick(60)  #fps for pygame

pygame.quit()
