import random
import time

import pygame
import sys

from environement import getEnvironment, tour

def affichageCreature():

    env = getEnvironment()
    screen = env[0]
    creatureArray = env[1]
    nourritureArray = env[2]


    # Initialisation
    pygame.init()

    # Créer une fenêtre
    screen = pygame.display.set_mode((screen[0], screen[1]))
    pygame.display.set_caption("jeu de la vie")

    # Couleurs
    WHITE = (255, 255, 255)
    
    
    countTour = 0

    # Boucle principale
    running = True
    while running:
        
        screen.fill(WHITE)

        # Gérer les événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        
        for nouriture in nourritureArray:
            x, y = nouriture.position
            pygame.draw.circle(screen, (255, 0, 0), (int(x), int(y)), nouriture.taille)
        
        for creat in creatureArray:
            x, y = creat.position
            pygame.draw.circle(screen, (0, 255, 0), (int(x), int(y)), creat.taille)
            



        print(len(creatureArray))
        tour()
        countTour +=1
        print("Tour" + str(countTour) + " fini")

        # Mettre à jour l'écran
        pygame.display.flip()
        time.sleep(2)

    # Quitter proprement
    pygame.quit()
    sys.exit()