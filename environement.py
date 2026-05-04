import math
import random
import copy
import numpy as np
from creature import creature
from nouriture import nouriture

screen = (800, 600)

creatureArray = []
nouritureArray = []
deadCreatureArray = []
bestTimeCreature = []



def initEnvironment():
    global creatureArray, nouritureArray
    creatureArray = []
    nouritureArray = []

    

    for nb in range(100):
        initCreature()

    for nb in range(5):
        initNouriture()


def initCreature():
        taille = random.randint(5,15)
        vitesse = math.exp(-taille * 0.4) * 80
        vision = math.exp(taille * 0.5) * 50


        rdImput = random.randint(1,100)
        rdHidden = random.randint(1,100)
        rdOutput = random.randint(1,10)
        randomSize = [rdImput, rdHidden, rdOutput]


        creatureArray.append(
            creature(vitesse, 
                    taille, 
                    vision, 
                    (screen[0]/2, screen[1]/2),
                    randomSize
                    )
            )

def initNouriture():
    energie = random.randint(1, 20)
    #peremption = random.randint(90, 100)
    peremption = 500
    nouritureArray.append(nouriture(energie, peremption))


def getEnvironment():
    return screen, creatureArray, nouritureArray

def getBestCreature() : 
    return bestTimeCreature

def deatCreature(creature):
    deadCreatureArray.append(creature)
    creatureArray.remove(creature)

def getDeadCreature():
    return deadCreatureArray

def deatNouriture(nouriture):
    nouriture.time = 0
    nouritureArray.remove(nouriture)

def reductionNouriture(nouriture, energie):
    nouriture.energie -= energie
    nouriture.taille = nouriture.energie * 5



def checkCollision(creature, nouriture):
    dx = creature.position[0] - nouriture.position[0]
    dy = creature.position[1] - nouriture.position[1]
    distance_squared = dx**2 + dy**2
    sum_radii_squared = (creature.taille + nouriture.energie) ** 2
    return distance_squared < sum_radii_squared



def tour():
    
    if random.random() < 0.3 and len(nouritureArray) < 5:
        energie = random.randint(1, 20)
        #peremption = random.randint(90, 100)
        peremption = None
        nouritureArray.append(nouriture(energie, peremption))

    tourCreature()
    
    tourNouriture()


           
def tourCreature():
    for creat in creatureArray[:]:
        
        #vitesse = creat.vitesse
        #creat.deplace(((random.random()-0.5)*vitesse, (random.random()-0.5)*vitesse), screen)

        vision = creat.regarder(creatureArray, nouritureArray)


        flattenVision = np.array(vision).flatten()

        imput = np.array([creat.energieActuel, *flattenVision , creat.taille, creat.vitesse])


        creat.action(imput)


        if creat.energieActuel <= 0 :
            deatCreature(creat)
            continue
        creat.timeAlive += 1


def tourNouriture():
    for nouriture in nouritureArray[:]:
        
        if (nouriture.time != None and nouriture.time <= 0) or nouriture.energie <= 0:
            deatNouriture(nouriture)
            continue
        elif nouriture.time != None :
           nouriture.time -= 1 



        creatureCandidate = []
        for creat in creatureArray:
            if checkCollision(creat, nouriture):
                creatureCandidate.append(creat)
        
        creatureCandidate.sort(reverse=True, key=lambda x:x.taille)        
           
        for creat in creatureCandidate:
            if nouriture.energie <= 0:
                break    
            
            gap = max(0.0, creat.energieMax - creat.energieActuel)
            energieEat = min(gap, nouriture.energie)
            creat.manger(energieEat)
            nouriture.energie -= energieEat
            
            if nouriture.energie <= 0:
                
                deatNouriture(nouriture)
        
        if nouriture in nouritureArray:
            nouriture.grandir()

        
def newGeneration():
    global bestTimeCreature

    deadCreatureArray.sort(reverse=True, key=lambda x:(x.timeAlive, x.nouritureManger))
    
    while len(creatureArray) < 5 :

        if len(deadCreatureArray) > 0 and bestTimeCreature[-1] > 0 :
            copyCreat = copy.deepcopy(deadCreatureArray[0])
            creatureArray.append(copyCreat.mutation(screen))
            deadCreatureArray.remove(deadCreatureArray[0]) 
        else :
            initCreature()
    
        
    resetDeadCreature()


    creatureArray.sort(reverse=True, key=lambda x:x.timeAlive)

    if len(creatureArray) > 0:
        bestTimeCreature.append(creatureArray[0].timeAlive)

        
    copyCreatureArray = creatureArray[:5]

    while len(creatureArray) < 100 :
        for creat in copyCreatureArray:
            if len(creatureArray) >= 100:
                break
            
            creat.energieActuel = creat.energieMax
            creat.nouritureManger = 0
            creat.timeAlive = 0
            copyCreat = copy.deepcopy(creat)
            creatureArray.append(copyCreat.mutation(screen))


def resetDeadCreature():
    deadCreatureArray.clear()