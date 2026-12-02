import pygame
import sys

pygame.init()

WIDTH = 700
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Spaceship Battle")
bullet_velocity=7
max_bullets=3
red_hit=pygame.USEREVENT+1
yellow_hit=pygame.USEREVENT+2

# Load images (make sure paths match your local files)
space_background = pygame.image.load("/Volumes/Data/Боби/Coding/Pro Python Game Develpment/space.jpeg")
spaceship_yellow = pygame.image.load("/Volumes/Data/Боби/Coding/Pro Python Game Develpment/spaceship_yellow.png")
spaceship_red = pygame.image.load("/Volumes/Data/Боби/Coding/Pro Python Game Develpment/spaceship_red.png")
font=pygame.font.SysFont("Calibri", 30)

size_img_red = pygame.transform.rotate(pygame.transform.scale(spaceship_red, (100, 100)), 270)
size_img_yellow = pygame.transform.rotate(pygame.transform.scale(spaceship_yellow, (100, 100)), 90)

# Define rect positions and sizes
red = pygame.Rect(500, 300, 100, 100)
yellow = pygame.Rect(100, 300, 100, 100)
rectangle=pygame.Rect(345,0,10,700)
VEL = 5  # Movement speed

def bulletd(yellow_bullets, red_bullets, yellow, red):
    for i in yellow_bullets:
        i.x+=bullet_velocity
        if red.colliderect(i):
            pygame.event.post(pygame.event.Event(red_hit))
            yellow_bullets.remove(i)
        elif i.x>WIDTH:
            yellow_bullets.remove(i)
    for i in red_bullets:
        i.x-=bullet_velocity
        if yellow.colliderect(i):
            pygame.event.post(pygame.event.Event(yellow_hit))
            red_bullets.remove(i)
        elif i.x<0:
            red_bullets.remove(i)
        

def yellow_spaceship(keys_pressed, yellow):
    if keys_pressed[pygame.K_LEFT] and yellow.x-VEL>0:
        yellow.x -= VEL
    if keys_pressed[pygame.K_RIGHT] and yellow.x+VEL+yellow.width<rectangle.x-40:
        yellow.x += VEL
    if keys_pressed[pygame.K_UP] and yellow.y-VEL>0:
        yellow.y -= VEL
    if keys_pressed[pygame.K_DOWN] and yellow.y+VEL+yellow.height<HEIGHT-15:
        yellow.y += VEL

def red_spaceship(keys_pressed, red):
    if keys_pressed[pygame.K_a] and red.x-VEL>rectangle.x+rectangle.width:
        red.x -= VEL
    if keys_pressed[pygame.K_d] and red.x+VEL+red.width<WIDTH-40:
        red.x += VEL
    if keys_pressed[pygame.K_w] and red.y-VEL>0:
        red.y -= VEL
    if keys_pressed[pygame.K_s] and red.y+VEL+red.height<HEIGHT-15:
        red.y += VEL

def display_on_screen(red,yellow,red_bullets,yellow_bullets,red_health,yellow_health):
    screen.blit(space_background, (0, 0))
    # Use the Rect coordinates instead of hardcoded numbers
    screen.blit(size_img_yellow, (yellow.x, yellow.y))
    screen.blit(size_img_red, (red.x, red.y))
    pygame.draw.rect(screen,"blue",rectangle)
    red_head_text=font.render("Health:" + str(red_health),1,"blue")
    yellow_head_text=font.render("Health" + str(yellow_health),1,"orange")
    screen.blit(red_head_text, (WIDTH-red_head_text.get_width()-10,10))
    screen.blit(yellow_head_text,(10,10))
    for i in red_bullets:
        pygame.draw.rect(screen,"white", i)
    for i in yellow_bullets:
        pygame.draw.rect(screen,"red", i)
    pygame.display.update()

clock = pygame.time.Clock()
FPS = 60
red_bullets=[]
yellow_bullets=[]
red_health=10
yellow_health=10
while True:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_h and len(yellow_bullets)<max_bullets:
                bullet=pygame.Rect(yellow.x + yellow.width, yellow.y + yellow.height//2-2,10,5)
                yellow_bullets.append(bullet)
            elif event.key==pygame.K_j and len(red_bullets)<max_bullets:
                bullet=pygame.Rect(red.x, red.y + red.height//2-2,10,5)
                red_bullets.append(bullet)
        if event.type==red_hit:
            red_health=red_health-1
        elif event.type==yellow_hit:
            yellow_health=yellow_health-1
    winner_text=""
    if red_health<=0:
        winner_text="Yellow wins!"
    elif yellow_health<=0:
        winner_text="Red wins!"
    if winner_text!="":
        draw_text=font.render(winner_text, True, "white")
        screen.blit(draw_text, (WIDTH/2-draw_text.get_width()/2, HEIGHT/2-draw_text.get_height()/2))
        pygame.display.update()
        pygame.time.delay(5000)
        break

    keys_pressed = pygame.key.get_pressed()
    red_spaceship(keys_pressed, red)
    yellow_spaceship(keys_pressed, yellow)
    display_on_screen(red, yellow, red_bullets, yellow_bullets, red_health, yellow_health)
    bulletd(yellow_bullets, red_bullets, yellow, red)
    
