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


# Fumo settings
def Mystia():
    sparrow = pg.image.load("Mystia-Fumo.jpg")
    SCREEN.blit(sparrow, ((SCREEN.get_width() / 2) - 225, (SCREEN.get_height() / 2) - 225))


def Udonge():
    reisen = pg.image.load("Udonge_Fumo.jpeg")
    SCREEN.blit(reisen, ((SCREEN.get_width() / 2) - 225, (SCREEN.get_height() / 2) - 225))


# Fumo amount
def font_and_fumos():
    fumos = font.render("Mystia Fumos: ", 30, False)
    listed = font.render(f"{number}", 30, False)
    SCREEN.blit(listed, (170, 2.25))
    SCREEN.blit(fumos, (0,0))


def increment_upgrade():
    increment = font.render("Fumo Power: " + str(increment_cost), 30, False)
    SCREEN.blit(increment, (0, SCREEN.get_height() - 100))


# Main loop
while running == True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False 

    SCREEN.fill("white")

    

    font_and_fumos()
    increment_upgrade()

    if (pg.mouse.get_pos() >= ((SCREEN.get_width() /2) - 250, (SCREEN.get_height() / 2) - 200) and 
        pg.mouse.get_pos() <= ((SCREEN.get_width() /2) + 250, (SCREEN.get_height() / 2) + 200)):
        if pg.mouse.get_pressed()[0]:
            number += click_amount
            font_and_fumos()
            pg.time.wait(500)

    if (pg.mouse.get_pos() >= (0, SCREEN.get_height() - 150) and
        pg.mouse.get_pos() <= (SCREEN.get_width() - 1480, SCREEN.get_height() - 50)):
        if pg.mouse.get_pressed()[0] and number >= increment_cost:
            number -= increment_cost
            click_amount *= 2
            increment_cost *= 2
            pg.time.wait(500)

    pg.display.flip()

    CLOCK.tick(30)


pg.quit()
