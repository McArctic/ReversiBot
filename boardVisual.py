import pygame
import sys

screen = None
clock = None

def init_board():
    global screen
    global clock
    pygame.init()
    pygame.init()
    screen = pygame.display.set_mode((1000, 1000))
    pygame.display.set_caption("Reversi")
    clock = pygame.time.Clock()




