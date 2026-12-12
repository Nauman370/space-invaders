import pygame
import random
import math

pygame.init()
screen_width=800
screen_height=600
screen=pygame.display.set_mode((screen_width,screen_height))
is_game_over=False
controls_pos_x=400
controls_pos_y=200
last_time=pygame.time.get_ticks()
time_pos_x=585
time_pos_y=560
exit_X=585
exit_Y=5
pygame.display.set_caption("Space Invaders")
bg_image=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\bg.jpg").convert()
bg_image=pygame.transform.scale(bg_image,(screen_width,screen_height))
font=pygame.font.Font("freesansbold.ttf",25)
score_val=0
score_X=5
score_Y=5
box_color=(0,175,245)
font_game_over=game_over_font=pygame.font.Font("freesansbold.ttf",100)
def show_score(x,y):
    user_score=font.render("Score="+str(score_val),True,(0,0,255))
    screen.blit(user_score,(x,y))
def game_over():
    game_ended=font_game_over.render("Game Over",True,(255,0,0))
    screen.blit(game_ended,(100,100))
def show_exit(x,y):
    exit=font.render("Press ESC to exit",True,(0,255,0))
    screen.blit(exit,(x,y))
def show_time(x,y):
        time=pygame.time.get_ticks()
        current_time=abs(last_time-time)
        elasped_time=current_time/1000
        time_text=font.render(f"Time:{elasped_time}",True,(255,255,255))
        screen.blit(time_text,(x,y))
def show_controls(x,y):
    box=pygame.draw.rect(screen,box_color,pygame.Rect(controls_pos_x,controls_pos_y,100,100))
    screen.blit(box,(x,y))

player_X=370
player_y=500
player_Xchange=0
player_y_change=0
spaceship_image=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\ss.png").convert_alpha()
spaceship_image=pygame.transform.scale(spaceship_image,(128,128))
invader_image=[]
invader_X=[]
invader_y=[]
invader_X_change=[]
invader_y_change=[]
no_of_invaders=12
alien_img=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\alien.png").convert_alpha()
alien_img=pygame.transform.scale(alien_img,(72,72))
clock_font=pygame.font.Font(None,48)
for i in (range(no_of_invaders)):
    invader_image.append(alien_img)
    invader_X.append(random.randint(64,200))
    invader_y.append(random.randint(30,200))
    invader_X_change.append(3)
    invader_y_change.append(20)

bulletImage=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\bullet.png").convert_alpha()
bulletImage=pygame.transform.scale(bulletImage,(50,50))
bullet_x=0
bullet_y=500
bullet_x_change=7
bullet_y_change=7
bullet_state="rest"

def iscollision(x1,x2,y1,y2):
    distance=math.sqrt(math.pow(x1-x2,2)+(math.pow(y1-y2,2)))
    if distance<=50:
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
clock=pygame.time.Clock()
running=True
while running:
    time=pygame.time.get_ticks()
    current_time=abs(last_time-time)
    if 1000<=current_time<=2000:
        for i in range(no_of_invaders):
            invader_X_change[i]=5.2
    elif 2000<=current_time<=4000:
        for i in range(no_of_invaders):
            invader_X_change[i]=6.4
    elif current_time>=5000:
        for i in range(no_of_invaders):
            invader_X_change[i]=8

    screen.blit(bg_image,(0,0))
    for event in pygame.event.get():

        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_a:
                player_Xchange=-5
            if event.key==pygame.K_ESCAPE:
                running=False
            if event.key==pygame.K_f:
                pygame.display.toggle_fullscreen()
            if event.key==pygame.K_d:
                player_Xchange=5
            if event.key==pygame.K_g:
                f_screen=False
            if event.key==pygame.K_SPACE:
                if bullet_state=="rest":
                    bullet_x=player_X
                    bullet_y=player_y
                    bullet(bullet_x,bullet_y)
            
        elif event.type==pygame.KEYUP:
            if event.key==pygame.K_a:
                player_Xchange=0
            if event.key==pygame.K_d:
                player_Xchange=0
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
            if abs(player_X-invader_X[i])<=80:
                for j in range(no_of_invaders):
                    invader_y[j]=2000
                game_over()
                is_game_over=True
                break
        if invader_X[i]<0:
            invader_y[i]+=invader_y_change[i]
            invader_X[i]=735
        if invader_X[i]>735:
            invader_y[i]+=invader_y_change[i]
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
    if is_game_over is True:
        game_over()
    player(player_X,player_y)
    show_score(score_X,score_Y)
    show_exit(exit_X,exit_Y)
    show_controls(controls_pos_x,controls_pos_y)
    show_time(time_pos_x,time_pos_y)
    pygame.display.update()

    clock.tick(75)