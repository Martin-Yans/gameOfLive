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
        energieMax = 100
        energieActuelle = 100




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

    for nouriture in nouritureArray:
        nouriture.time -= 1
        if nouriture.time <= 0 and nouriture.energie <= 0:
            deatNouriture(nouriture)
            continue

        creatureCandidate = []
        for creat in creatureArray:
            if checkCollision(creat, nouriture):
                creatureCandidate.append(creat)

        creatureCandidate.sort(reverse=True, key=lambda x:x.taille)

        for creat in creatureCandidate:
            energieEat = min(creat.energieMax - creat.energieActuel, nouriture.energie)
            if nouriture.time <= 0 and nouriture.energie <= 0:
                deatNouriture(nouriture)
                break
            creat.manger(energieEat)
            nouriture.energie -= energieEat
            
        
        nouriture.grandir()


def checkCollision(creature, nouriture):
    dx = creature.position[0] - nouriture.position[0]
    dy = creature.position[1] - nouriture.position[1]
    distance_squared = dx**2 + dy**2
    sum_radii_squared = (creature.taille + nouriture.taille) ** 2
    return distance_squared < sum_radii_squared


