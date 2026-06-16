import pygame,random
SCREEN_WIDTH,SCREEN_HEIGHT=800,500
pygame.init()
screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("Space invaders project part1 homework")
WHITE=(255,255,255)
PLAYER_COLOR=(0,255,0)
ENEMY_COLOR=(255,0,0)
player_width,player_height=50,50
player_x,player_y=SCREEN_WIDTH//2,SCREEN_HEIGHT-100
player_speed=5
player=pygame.Rect(player_x,player_y,player_width,player_height)
enemy_width,enemy_height=50,50
num_of_enemies=7
enemies=[]
for _i in range(num_of_enemies):
    enemies.append(pygame.Rect(random.randint(0,SCREEN_WIDTH-enemy_width),random.randint(0,SCREEN_HEIGHT-enemy_height),enemy_width,enemy_height))
score=0
font=pygame.font.Font(None,36)
def show_score():
    screen.blit(font.render("Score:"+str(score),True,WHITE),(10,10))
running=True
clock=pygame.time.Clock()
while running:
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT]and player.left>0:
        player.x-=player_speed
    if keys[pygame.K_RIGHT]and player.right<SCREEN_WIDTH:
        player.x+=player_speed
    if keys[pygame.K_UP]and player.top>0:
        player.y-=player_speed
    if keys[pygame.K_DOWN]and player.bottom<SCREEN_HEIGHT:
        player.y+=player_speed
    for enemy in enemies:
        if player.colliderect(enemy):
            score+=1
            enemy.x=random.randint(0,SCREEN_WIDTH-enemy_width)
            enemy.y=random.randint(0,SCREEN_HEIGHT-enemy_height)
    pygame.draw.rect(screen,PLAYER_COLOR,player)
    for enemy in enemies:
        pygame.draw.rect(screen,ENEMY_COLOR,enemy)
    show_score()
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
