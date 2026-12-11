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

def show_score(x,y):
    user_score=("Score="+str(score_val),True,(0,0,255))
    pygame.screen.blit(user_score,(x,y))
def game_over():
    game_ended=("Game Over"+str(game_over_font),True,(255,0,0))
    pygame.screen.blit(game_ended,(100,100))
