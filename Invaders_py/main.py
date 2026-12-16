import pygame
import random

#global vars
w = 1360
h = 768
playerXY = [int(w * 0.45),int(h * 0.5)]
V = [0, 0, 1]
buildingx = int(w * 0.25)
buildingy = int(h * 0.25)

enemyXY = [int(w * 0.45),  int(h * 0.2)]
eV = [0, 0, 2]


#Global methods
def Player(x, y):
    screen.blit(eIMG, (x, y))


def Enemy(x, y):
    screen.blit(eIMG, (x, y))


def DrawBuilding(x, y, d1, d2):
    dx = x
    dy = y
    for i in range(0, 7):
        screen.blit(stack1, (x + dx, y + dy))
        dx += d1
        dy += d2
    for i in range(0, 27):
        screen.blit(stack2, (x + dx, y + dy))
        dx += d1
        dy += d2
    screen.blit(stack3, (x + dx,  y + dy))


#initialize pygame
pygame.init()
screen = pygame.display.set_mode((w, h))
clock = pygame.time.Clock()

# Loading assets
icon = pygame.image.load('CASCA.png')
pIMG = pygame.image.load('tr1ck6.png')
eIMG = pygame.image.load('ufo.png')
stack1 = pygame.image.load('stack1.png')
stack2 = pygame.image.load('stack2.png')
stack3 = pygame.image.load('stack3.png')

# Setup
pygame.display.set_caption("Space Invader")
pygame.display.set_icon(icon)

#Game loop
gameOn = True
while gameOn:
    dt = clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameOn = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                V[0] = -V[2]
            elif event.key == pygame.K_RIGHT:
                V[0] = V[2]
            elif event.key == pygame.K_UP:
                V[1] = -V[2]
            elif event.key == pygame.K_DOWN:
                V[1] = V[2]
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                V[0] = 0
            elif event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                V[1] = 0

    #Limit player to screen
    if playerXY[0] < 1:
        playerXY[0] = 1
    if playerXY[0] > w - 73:
        playerXY[0] = w - 73
    if playerXY[1] < 1:
        playerXY[1] = 1
    if playerXY[1] > h-50:
        playerXY[1] = h-50

    screen.fill((12, 15, 17))  #RGB
    playerXY = [playerXY[0]+V[0]*dt, playerXY[1]+V[1]*dt]
    Enemy(enemyXY[0],  enemyXY[1])
    DrawBuilding(buildingx-20,  buildingy-20,  (buildingx-playerXY[0])/110,  (buildingy-playerXY[1])/80)
    Player(playerXY[0], playerXY[1])
    #DrawBuilding(150,  280,  (150-playerXY[0])/100,  (280-playerXY[1])/100)
    #DrawBuilding(600,  80,  (500-playerXY[0])/100,  (80-playerXY[1])/100)

    pygame.display.update()
