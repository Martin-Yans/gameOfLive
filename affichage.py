import time

import pygame
import sys

from environement import getEnvironment, tour, newGeneration
from creature import creature


def affichageCreature():

    env = getEnvironment()
    screenScale = env[0]
    creatureArray = env[1]
    nourritureArray = env[2]


    # Initialisation
    pygame.init()

    # Créer une fenêtre
    screen = pygame.display.set_mode((screenScale[0], screenScale[1]))
    pygame.display.set_caption("jeu de la vie")

    # Couleurs
    WHITE = (255, 255, 255)
    
    countGeneration = 0
    

    # Boucle principale
    running = True
    while running:
        
        screen.fill(WHITE)

        # Gérer les événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False



        countGeneration += 1
        print("generation : " + str(countGeneration))
     
        
        countTour = 0
        
        while len(creatureArray) > 20 and countTour < 1000:

            screen.fill(WHITE)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
        
            tour()
            for nouriture in nourritureArray:
                x, y = nouriture.position
                pygame.draw.circle(screen, (255, 0, 0), (int(x), int(y)), nouriture.energie)
            
            for creat in creatureArray:
                x, y = creat.position
                pygame.draw.circle(screen, (0, 255, 0), (int(x), int(y)), creat.taille)

            print(len(creatureArray))
            print(creatureArray[0].statCreature())

            countTour +=1
            print("Tour" + str(countTour))
            
            
            pygame.display.flip()
            #time.sleep(0.01)
        

        newGeneration()
        
        # Mettre à jour l'écran
        pygame.display.flip()
        

    # Quitter proprement
    pygame.quit()
    sys.exit()