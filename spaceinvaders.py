import pygame
import random
import math

pygame.init()
screen_width=800
screen_height=600
screen=pygame.display.set_mode((screen_width,screen_height))
is_game_over=False
is_game_over1=False
controls_pos_x=91
controls_pos_y=5
last_time=pygame.time.get_ticks()
end_time=0
time_pos_x=585
time_pos_y=560
exit_X=585
exit_Y=5
pygame.display.set_caption("Space Invaders")
bg_image=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\bg.jpg").convert()
bg_image=pygame.transform.scale(bg_image,(screen_width,screen_height))
font=pygame.font.Font("freesansbold.ttf",10)
score_val=0
score_X=5
score_Y=5
final_scoreX=200
final_scoreY=200

box_color=(26, 44, 68)
font_game_over1=game_over_font=pygame.font.Font("freesansbold.ttf",45)
font_game_over=game_over_font=pygame.font.Font("freesansbold.ttf",45)
def show_score(x,y):
    user_score=font.render("Score="+str(score_val),True,(0,0,255))
    screen.blit(user_score,(x,y))
def game_over_1():
    game_ended=font_game_over.render("Game Over, Alien got too close",True,(255,0,0))
    screen.blit(game_ended,(100,100))
    show_final_score()
def game_over_2():
    game_ended1=font_game_over1.render("Game Over, You've been shot",True,(255,0,0))
    screen.blit(game_ended1,(100,100))
    show_final_score()
def show_exit(x,y):
    exit=font.render("Press ESC to close",True,(0,255,0))
    screen.blit(exit,(x,y))
def show_time(x,y):
        now=end_time if end_time else pygame.time.get_ticks()
        elasped_time=(now-last_time)/1000
        time_text=font.render(f"Time:{elasped_time}",True,(255,255,255))
        screen.blit(time_text,(x,y))
def show_controls(x,y):
    box=pygame.draw.rect(screen,box_color,pygame.Rect(controls_pos_x,controls_pos_y,430,40))
    box_text=font.render('A to move left, D to right, Space to shoot F to toggle fullscreen,to replay rerun the game',True,(255,255,255))
    text_box=box_text.get_rect(center=box.center)
    screen.blit(box_text,text_box)
def show_final_score():
    final_time=font.render("Your score is:{score_val}",True,(255,255,255))
    screen.blit(final_time,(200,500))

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
no_of_invaders=16
alien_img=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\alien.png").convert_alpha()
alien_img=pygame.transform.scale(alien_img,(72,72))
clock_font=pygame.font.Font(None,48)
for i in (range(no_of_invaders)):
    invader_image.append(alien_img)
    invader_X.append(random.randint(64,200))
    invader_y.append(random.randint(30,200))
    invader_X_change.append(random.randint(3,7))
    invader_y_change.append(25)
explosion=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\explosion.png").convert_alpha()
explosion=pygame.transform.scale(explosion,(50,50))
bulletImage=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\bullet.png").convert_alpha()
bulletImage=pygame.transform.scale(bulletImage,(50,50))
enemy_bullet_image=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\space-invaders\alienbullet.png").convert_alpha()
enemy_bullet_image=pygame.transform.scale(enemy_bullet_image,(50,50))
enemy_bullet_x=0
enemy_bullet_y=200
enemy_bullet_x_change=5
enemy_bullet_y_change=5
enemy_bullet_state="rest"
bullet_x=0
bullet_y=500
bullet_x_change=7
bullet_y_change=7
bullet_state="rest"
explosion_x=player_X
explosion_y=player_y
explosion_state=False
explosion_start=0
explosion_duration=400
def show_explosion():
    global explosion_state
    if explosion_state==True:
        explosion_time=(pygame.time.get_ticks()-explosion_start)
        screen.blit(explosion,(explosion_x,explosion_y))
        if explosion_time>explosion_duration:
            explosion_state=False
def iscollision(x1,x2,y1,y2):
    distance=math.sqrt(math.pow(x1-x2,2)+(math.pow(y1-y2,2)))
    if distance<=40:
        return True
    else:
        return False
def iscollision_enemy(x1,x2,y1,y2):
    distance1=math.sqrt(math.pow(x1-x2,2)+(math.pow(y1-y2,2)))
    if distance1<=45:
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
def enemybullet(x,y):
    global enemy_bullet_state
    screen.blit(enemy_bullet_image,(x,y))
    enemy_bullet_state="fire"
clock=pygame.time.Clock()
running=True
while running:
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
            if event.key==pygame.K_RIGHT:
                player_Xchange=5
            if event.key==pygame.K_LEFT:
                player_Xchange=-5
            if event.key==pygame.K_SPACE:

                if bullet_state=="rest" and  not (is_game_over or is_game_over1):
                    bullet_x=player_X
                    bullet_y=player_y
                    bullet(bullet_x,bullet_y)
        elif event.type==pygame.KEYUP:
            if event.key==pygame.K_a:
                player_Xchange=0
            if event.key==pygame.K_d:
                player_Xchange=0
            if event.key==pygame.K_RIGHT:
                player_Xchange=0
            if event.key==pygame.K_LEFT:
                player_Xchange=0
    dead=is_game_over or is_game_over1
    if dead and end_time==0:
        end_time=pygame.time.get_ticks()

    if not dead:
        player_X+=player_Xchange
        for i in range(no_of_invaders):
            invader_X[i]+=invader_X_change[i]
        if bullet_y<=0:
            bullet_y=player_y
            bullet_state="rest"
        if bullet_state=="fire":
            bullet(bullet_x,bullet_y)
            bullet_y-=bullet_y_change
        if enemy_bullet_y>=600:
            enemy_bullet_state="rest"
        if enemy_bullet_state=="fire":
            enemybullet(enemy_bullet_x,enemy_bullet_y)
            enemy_bullet_y+=enemy_bullet_y_change
        for i in range(no_of_invaders):
            if invader_y[i]>=500:
                if abs(player_X-invader_X[i])<=80:
                    for j in range(no_of_invaders):
                        invader_y[j]=2000
                    is_game_over=True
                    break
            if invader_X[i]<0:
                invader_y[i]+=invader_y_change[i]
                invader_X[i]=735
            if invader_X[i]>735:
                invader_y[i]+=invader_y_change[i]
                invader_X[i]=0
            if enemy_bullet_state=="fire":
                enemy_collision=iscollision_enemy(enemy_bullet_x+25,player_X+48,enemy_bullet_y+25,player_y+74)
                if enemy_collision and not is_game_over1:
                    explosion_x=player_X+48-25
                    explosion_y=player_y+74-25
                    explosion_start=pygame.time.get_ticks()
                    explosion_state=True
                    is_game_over1=True
            collision=iscollision(bullet_x+25,invader_X[i]+36,bullet_y+25,invader_y[i]+36)
            if collision and bullet_state=="fire":
                score_val+=1
                bullet_y=player_y
                bullet_state="rest"
                invader_X[i]=random.randint(64,736)
                invader_y[i]=random.randint(30,200)
                invader_X_change[i]*=-1
        if enemy_bullet_state=="rest":
            shooter=random.randint(0,no_of_invaders-1)
            enemy_bullet_x=invader_X[shooter]
            enemy_bullet_y=invader_y[shooter]
            enemybullet(enemy_bullet_x,enemy_bullet_y)
        if player_X<=16:
            player_X=16
        elif player_X>=750:
            player_X=750

    for i in range(no_of_invaders):
        invader(invader_X[i],invader_y[i],i)
    if is_game_over:
        game_over_1()
    if is_game_over1:
        game_over_2()
    if not is_game_over1:
        player(player_X,player_y)
    show_score(score_X,score_Y)
    show_exit(exit_X,exit_Y)
    show_controls(controls_pos_x,controls_pos_y)
    show_time(time_pos_x,time_pos_y)
    show_explosion()
    pygame.display.update()
    clock.tick(75)