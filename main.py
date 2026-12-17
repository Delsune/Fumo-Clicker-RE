import pygame as pg
import random


# Initialises pygame
pg.init()


# Window settings
WIDTH = 1680
HEIGHT = 840

SCREEN = pg.display.set_mode((WIDTH, HEIGHT))
CLOCK = pg.time.Clock()

running = True


# Fumo settings
def fumo():
    image = pg.image.load("Mystia-Fumo.jpg")
    SCREEN.blit(image, ((SCREEN.get_width() / 2) - 225, (SCREEN.get_height() / 2) - 225))


number = 0


# Font settings and Fumo amount
def font_and_fumos():
    font = pg.font.SysFont("Times New Roman", 30)
    fumos = font.render("Mystia Fumos: ", 30, False)
    listed = font.render(f"{number}", 30, False)
    SCREEN.blit(listed, (185, 4.5))
    SCREEN.blit(fumos, (0,0))


# Fumo amount


# Main loop
while running == True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    SCREEN.fill("white")

    fumo()
    font_and_fumos()

    if pg.mouse.get_pressed()[0]:
        number += 1
        font_and_fumos()
        pg.time.wait(150)

    pg.display.flip()

    CLOCK.tick(30)


pg.quit()
