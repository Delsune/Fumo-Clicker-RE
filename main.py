import pygame as pg
import random


# Initialises pygame and global settings
pg.init()
number = 0 # Number of fumos counted
click_amount = 1 # Fumos/click
increment_cost = 1 # Cost of increment upgrades
auto_cost = 1 # Cost of autos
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


# Collision shape for fumo
def fumo_collision():
    pg.draw.circle(SCREEN, 
                   (0, 0, 0), 
                   [SCREEN.get_width() / 2, 
                    SCREEN.get_height() / 2], 
                   400, 
                   3)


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


# Upgrade collision shapes
def increment_collision():
    pg.draw.rect(SCREEN, 
                 (0, 0, 0), 
                 pg.Rect(0, 
                         SCREEN.get_height() - 103, 
                         150, 
                         30), 
                 1)


def auto_collision():
    pg.draw.rect(SCREEN, 
                 (0, 0, 0), 
                 pg.Rect(0, 
                         SCREEN.get_height() - 750, 
                         140, 
                         30), 
                 1)


# Upgrades
def increment_upgrade():
    increment = font.render("Fumo Power: " + str(increment_cost), 30, False)
    add_to_screen(increment, 
                  0, 
                  SCREEN.get_height() - 102.5)


def autoplay():
    auto = font.render("Auto Power: " + str(auto_cost), 30, False)
    add_to_screen(auto, 
                  0, 
                  SCREEN.get_height() - 750)


# Main loop
while running == True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False 

    SCREEN.fill("white")

    fumo_collision()
    increment_collision()
    auto_collision()

    if number < 1000000:
        mystia()
    elif number >= 1000000 and number < 5000000:
        reimu()
    elif number >= 5000000 and number < 10000000:
        udonge()
    elif number >= 10000000 and number < 20000000:
        satori()
    else:
        ran()

    font_and_fumos()
    increment_upgrade()
    autoplay()

    if (pg.mouse.get_pos() <= ((SCREEN.get_width() / 2) + 300, 
                               (SCREEN.get_height() / 2) + 300) 
        and
        pg.mouse.get_pos() >= ((SCREEN.get_width() / 2) - 300, 
                               (SCREEN.get_height() /2) - 300)):
        if pg.mouse.get_pressed()[0]:
            number += click_amount
            font_and_fumos()
            pg.time.wait(250)

    if (pg.mouse.get_pos() >= (0, 
                               SCREEN.get_height() - (102.5 + 30)) 
        and
        pg.mouse.get_pos() <= (SCREEN.get_width() - 1480, 
                               SCREEN.get_height() - (102.5 - 30))):
        if pg.mouse.get_pressed()[0] and number >= increment_cost:
            number -= increment_cost
            click_amount *= 2
            increment_cost *= 2
            pg.time.wait(500)

    pg.display.flip()

    CLOCK.tick(30)


pg.quit()
