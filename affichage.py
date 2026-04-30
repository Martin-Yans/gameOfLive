import random
import time

import pygame
import sys

from environement import getEnvironment, tour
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
        

            for nouriture in nourritureArray:
                x, y = nouriture.position
                pygame.draw.circle(screen, (255, 0, 0), (int(x), int(y)), nouriture.energie)
            
            for creat in creatureArray:
                x, y = creat.position
                pygame.draw.circle(screen, (0, 255, 0), (int(x), int(y)), creat.taille)

            print(len(creatureArray))
            print(creatureArray[0].statcreature())
                

            countTour +=1
            print("Tour" + str(countTour))
            
            tour()
            pygame.display.flip()
            time.sleep(0.01)
        

        creatureArray.sort(reverse=True, key=lambda x:x.energieActuel)
        copyCreatureArray = creatureArray[:20]
        creatureArray.clear()
        for creat in copyCreatureArray:
            creatureArray.append(creat)
            for _ in range(4):
                
                creatureArray.append(creature(creat.vitesse + creat.vitesse * (random.uniform(-0.2, 0.2)),
                                    (creat.taille + creat.taille * (random.uniform(-0.2, 0.2))), 
                                    (creat.vision + creat.vision * (random.uniform(-0.2, 0.2))), 
                                    (min(creat.position[0] + random.randint(-10, 10), screenScale[0]), 
                                     min(creat.position[1] + random.randint(-10, 10), screenScale[1]))))
        
        # Mettre à jour l'écran
        pygame.display.flip()
        

    # Quitter proprement
    pygame.quit()
    sys.exit()