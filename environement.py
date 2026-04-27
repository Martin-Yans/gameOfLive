import math
import random
from creature import creature
from nouriture import nouriture

sceen = (800, 600)

creatureArray = []
nouritureArray = []

def setEnvironment():
    global creatureArray, nouritureArray
    creatureArray = []
    nouritureArray = []

    

    for nb in range(100):

        
        taille = random.randint(5,15)
        vitesse = math.exp(-taille * 0.1) * 80
        vision = math.exp(taille * 0.01) * 50
        energieMax = 5*taille
        energieActuelle = energieMax




        creatureArray.append(creature(vitesse, 
                                      energieMax, energieActuelle, 
                                      taille, 
                                      vision, 
                                      (random.randint(0, 800), random.randint(0, 600))))
    

    for nb in range(10):
        energie = random.randint(1, 20)
        peremption = random.randint(5, 20)
        nouritureArray.append(nouriture(energie, peremption))


def getEnvironment():
    return sceen, creatureArray, nouritureArray

def deatCreature(creature):
    creatureArray.remove(creature)

def deatNouriture(nouriture):
    nouriture.time = 0
    nouritureArray.remove(nouriture)

def reductionNouriture(nouriture, energie):
    nouriture.energie -= energie
    nouriture.taille = nouriture.energie * 5

def tour():
    for creat in creatureArray:
        vitesse = creat.vitesse
        creat.deplace(((random.random()-0.5)*vitesse, (random.random()-0.5)*vitesse))
        if creat.energieActuel <= 0 :
            deatCreature(creat)
            continue
    index = 0
    for nouriture in nouritureArray[:]:
        index += 1 
        nouriture.time -= 1
        if nouriture.time <= 0 or nouriture.energie <= 0:
            deatNouriture(nouriture)
            continue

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
                
           
            



        
                


def checkCollision(creature, nouriture):
    dx = creature.position[0] - nouriture.position[0]
    dy = creature.position[1] - nouriture.position[1]
    distance_squared = dx**2 + dy**2
    sum_radii_squared = (creature.taille + nouriture.energie) ** 2
    return distance_squared < sum_radii_squared


