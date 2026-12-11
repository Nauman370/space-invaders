import pygame
import random
import math

pygame.init()
screen_width=800
screen_height=600
screen=pygame.display.set_mode((screen_width,screen_height))

pygame.display.set_caption("Space Invaders")

score_val=0
score_X=5
score_Y=5
pygame.font.Font("itallic",25)

game_over_font=pygame.font.Font("bold",100)
