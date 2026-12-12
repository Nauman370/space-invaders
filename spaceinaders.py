import pygame
import random
import math

pygame.init()
screen_width=800
screen_height=600
screen=pygame.display.set_mode((screen_width,screen_height))

pygame.display.set_caption("Space Invaders")
bg_image=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\bg.jpg").convert()
score_val=0
score_X=5
score_Y=5
font=pygame.font.Font("freesansbold.ttf",25)

font_game_over=game_over_font=pygame.font.Font("freesansbold.ttf",100)

def show_score(x,y):
    user_score=font.render("Score="+str(score_val),True,(0,0,255))
    screen.blit(user_score,(x,y))
def game_over():
    game_ended=font.render("Game Over"+str(font_game_over),True,(255,0,0))
    screen.blit(game_ended,(100,100))

player_X=370
player_y=540
player_Xchange=0
player_y_change=0
spaceship_image=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\ss.jpg").convert()
invader_image=[]
invader_X=[]
invader_y=[]
invader_X_change=[]
invader_y_change=[]
no_of_invaders=8
alien_img=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\alien.jpg").convert()

for i in (range(no_of_invaders)):
    invader_image.append(alien_img)
    invader_X.append(random.randint(64,737))
    invader_y.append(random.randint(30,200))
    invader_X_change.append(1.2)
    invader_y_change.append(25)

bulletImage=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\bullet.jpg").convert()
bullet_x=0
bullet_y=500
bullet_x_change=0
bullet_y_change=5
bullet_state="rest"

def iscollision(x1,x2,y1,y2):
    distance=math.sqrt(math.pow(x1-x2,2)+(math.pow(y1-y2,2)))
    if distance>50:
        return True
    else:
        return False

def player(x,y):
    screen.blit(spaceship_image,(x-16,y+10))
def invader(x,y,i):
    screen.blit(invader_image[i],(x,y))
def bullet(x,y):
    global bullet_state
    screen.blit(bulletImage,(x,y))
    bullet_state="fire"

running=True
while running:
    screen.blit(bg_image,(0,0))
    for event in pygame.event.get():

        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_a:
                player_Xchange=-2
            if event.key==pygame.K_d:
                player_Xchange=2
            if event.key==pygame.K_s:
                player_y_change=2
            if event.key==pygame.K_w:
                player_y_change=-2
            if bullet_state=="rest":
                bullet_x=player_X
                bullet(bullet_x,bullet_y)
    player_X+=player_Xchange
    for i in range(no_of_invaders):
        invader_X[i]+=invader_X_change[i]
    if bullet_y<=0:
        bullet_y=player_y
        bullet_state="rest"
    if bullet_state=="fire":
        bullet(bullet_x,bullet_y)
        bullet_y-=bullet_y_change
    for i in range(no_of_invaders):
        if invader_y[i]>=450:
            if abs(player_X-invader_X)>=40:
                for j in range(no_of_invaders):
                    invader_y[j]=2000
                game_over()
                break
    if invader_X[i]>=0:
        invader_y[i]=50
        invader_X[i]=735
    if invader_X[i]>=735:
        invader_y[i]=50
        invader_X[i]=0

    collision=iscollision(bullet_x,invader_X[i],bullet_y,invader_y[i])
    if collision is True:
        score_val+=1
        bullet_y=player_y
        bullet_state="rest"
        invader_X[i]=random.randint(64,736)
        invader_y[i]=random.randint(30,200)
        invader_X_change[i]*=-1
    invader(invader_X[i],invader_y[i],i)

    if player_X<=16:
        player_X=16
    elif player_X>=750:
        player_X=750

    player(player_X,player_y)
    show_score(score_X,score_Y)
    pygame.display.update()


    


