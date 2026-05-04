import numpy as np
import matplotlib.pyplot as plt


import pygame
import sys

from environement import getEnvironment, tour, newGeneration, getBestCreature


countGeneration = 0

def affichageGraphicCreature():

    # Initialisation
    pygame.init()



    global countGeneration

    env = getEnvironment()
    screenScale = env[0]
    creatureArray = env[1]
    nourritureArray = env[2]
    
    
    # Créer une fenêtre
    screen = pygame.display.set_mode((screenScale[0], screenScale[1]))
    pygame.display.set_caption("jeu de la vie")

    # Couleurs
    WHITE = (255, 255, 255)
    
    
    

    # Boucle principale
    running = True
    while running:
        
        screen.fill(WHITE)

        # Gérer les événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False



        countGeneration += 1
        #if countGeneration % 10 == 0 :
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



            countTour +=1
            #if countTour % 100 == 0:
            print("Tour" + str(countTour))
            print(len(creatureArray))
            
            pygame.display.flip()
            #time.sleep(0.01)
        

        newGeneration()
        
        # Mettre à jour l'écran
        pygame.display.flip()
        

    pygame.quit()
    statisticalChart()
    sys.exit()


def statisticalChart():
    s = getBestCreature()
    if len(s) == 0:
        print("statisticalChart: aucune donnée (bestTimeCreature vide).")
        return

    t = np.arange(len(s))
    s_arr = np.asarray(s, dtype=float)

    fig, ax = plt.subplots(figsize=(10, 6), dpi=100)

    ax.plot(t, s_arr)

    ax.set(xlabel="Génération (indice)", ylabel="Meilleur timeAlive")
    ax.grid()

    fig.savefig("liveOfGeneration.png")
    plt.show()
    plt.close(fig)
