import pygame as pg
import random


# Initialises pygame and global settings
pg.init()
number = 0 # Number of fumos counted
click_amount = 1 # Fumos/click
increment_cost = 1 # Cost of increment upgrades
font = pg.font.SysFont("Times New Roman", 28) # Font used for text


# Window settings
WIDTH = 1680
HEIGHT = 840

SCREEN = pg.display.set_mode((WIDTH, HEIGHT))
CLOCK = pg.time.Clock()

running = True


# Helper functions
def add_to_screen(thing, x, y):
    SCREEN.blit(thing, (x, y))


# Fumo settings
def mystia():
    sparrow = pg.image.load("Mystia-Fumo.jpg")
    add_to_screen(sparrow, 
                  (SCREEN.get_width() / 2) - 225, 
                  (SCREEN.get_height() / 2) - 225)


def udonge():
    reisen = pg.image.load("Udonge_Fumo.jpeg")
    add_to_screen(reisen, 
                  (SCREEN.get_width() / 2) - 200, 
                  (SCREEN.get_height() / 2) - 300)


def reimu():
    red_and_white = pg.image.load("Reimu-Fumo")
    add_to_screen(red_and_white, 
                  (SCREEN.get_width() / 2) - 200, 
                  (SCREEN.get_height() / 2) - 335)


def satori():
    komeiji = pg.image.load("Satori-Fumo.png")
    add_to_screen(komeiji, 
                  (SCREEN.get_width() / 2) - 220, 
                  (SCREEN.get_height() / 2) - 200)


def ran():
    best_girl = pg.image.load("Ran-Fumo.jpg")
    add_to_screen(best_girl, 
                  (SCREEN.get_width() / 2) - 150, 
                  (SCREEN.get_height() / 2) - 200)


# Fumo amount
def font_and_fumos():
    fumos = font.render("Fumos: " + str(number), 30, False)
    add_to_screen(fumos, 0,0)


# Upgrades
def increment_upgrade():
    increment = font.render("Fumo Power: " + str(increment_cost), 30, False)
    add_to_screen(increment, 
                  0, 
                  SCREEN.get_height() - 102.5)


# Main loop
while running == True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False 

    SCREEN.fill("white")

    if number < 1000000:
        mystia()
    elif number >= 1000000 and number < 1000000000:
        reimu()
    elif number >= 1000000000 and number < 1000000000000:
        udonge()
    elif number >= 1000000000000 and number < 1000000000000000:
        satori()
    else:
        ran()

    font_and_fumos()
    increment_upgrade()

    if number >= 5000000000000000:
        rebirth()

    x_pos, y_pos = pg.mouse.get_pos() # Tracks mouse position

    if ((SCREEN.get_width() / 2) - 400 <= x_pos <= (SCREEN.get_width() / 2) + 400) and ((SCREEN.get_height() / 2) - 400 <= y_pos <= (SCREEN.get_height() / 2) + 400):
        if pg.mouse.get_pressed()[0]:
            number += click_amount
            font_and_fumos()
            pg.time.wait(250)

    if (0 <= x_pos <= SCREEN.get_width() - 1450) and (SCREEN.get_height() - 132.5 <= y_pos <= SCREEN.get_height() - 72.5):
        if pg.mouse.get_pressed()[0] and number >= increment_cost:
            number -= increment_cost
            click_amount *= 2
            increment_cost *= 2
            pg.time.wait(500)

    pg.display.flip()

    CLOCK.tick(30)


pg.quit()
