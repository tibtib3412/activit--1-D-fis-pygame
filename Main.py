import pygame, sys
from pygame.locals import QUIT
import time
pygame.init()
fenetre = pygame.display.set_mode((400, 300))
fenetre.fill("#0B003D")
pygame.display.set_caption("mon jeu avec pygame")
FPS = 0.1
horloge = pygame.time.Clock()
def dessiner() :
    fenetre.fill("#0B003D")
    pygame.draw.rect(fenetre, "#B4A1FF", (50,10,200,250))
    pygame.draw.circle(fenetre, "#6A5FCF", (200, 60), 40, 4)
    pygame.draw.circle(fenetre, "#6A5FCF", (100, 60), 40, 4)
    pygame.draw.circle(fenetre, "#000000", (200, 60), 10)
    pygame.draw.circle(fenetre, "#000000", (100, 60), 10)
    pygame.draw.line( fenetre, "#1900FF", (150, 120), (150,150), 8)
    pygame.draw.ellipse( fenetre, "#75709E", (60,170,180,80))
    pygame.display.update()
while True :
    temps = time.time()
    print ("Durée en s : ", time.time() - temps)
    for event in pygame.event.get():
        if event.type == QUIT :
            pygame.quit()
            sys.exit()
    dessiner()
    horloge.tick(FPS) 
