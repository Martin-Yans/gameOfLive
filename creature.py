import random
import brain
import math
import numpy as np


class creature:
    def __init__(self, vitesse, taille, vision, position, randomSize):
        self.vitesse = vitesse
        self.taille = min(20, max(2, taille))
        self.energieMax = 5 * self.taille
        self.energieActuel = self.energieMax
        self.vision = max(0, vision)
        self.position = position
        self.imputSize = randomSize[0]
        self.hiddenSize = randomSize[1]
        self.brain = brain.brain(randomSize[0],randomSize[1]) #,randomSize[2]
        self.timeAlive = 0
        self.nouritureManger = 0


    def statCreature(self) :
        return ("la vitesse est de " + str(self.vitesse) 
        + " , l'energie max est de " + str(self.energieMax) 
        + " , l'energie actuel est de " + str(self.energieActuel) 
        + " , la taille est de " + str(self.taille) 
        + " , la vision est de " + str(self.vision) 
        + " , la position est de " + str(self.position)
        + " , le temps de vie est de " + str(self.timeAlive))


    def deplace(self, diretion, vitesse):

        from environement import screen

        w, h = screen

        if vitesse > self.vitesse :
            vitesse = self.vitesse

        directionHorizontal = math.cos(diretion * (2 * math.pi))
        directionVertical = math.sin(diretion * (2 * math.pi))

        mouvementHorizontal =  directionHorizontal * vitesse
        mouvementVertical = directionVertical * vitesse


        horizontalDeplacement = max(0, min(w, self.position[0] + mouvementHorizontal))
        verticalDeplacement = max(0, min(h, self.position[1] + mouvementVertical))

    
        deplacement_reel_x = abs(horizontalDeplacement - self.position[0])
        deplacement_reel_y = abs(verticalDeplacement - self.position[1])
        
        self.position = (horizontalDeplacement, verticalDeplacement)

        distance = math.sqrt(deplacement_reel_x**2 + deplacement_reel_y**2)

        self.energieActuel -= 1 + (distance * self.taille * 0.1)
        if self.energieActuel > self.energieMax :
            self.energieActuel = self.energieMax




    def action(self,input_info):

        input_info = np.asarray(input_info, dtype=float).ravel()

        n = self.brain.input_size
        vec = input_info[: min(len(input_info), n)]

        if vec.size < n:
            vec = np.pad(vec, (0, n - vec.size))

        output = self.brain.forward(vec)

        self.deplace(output[0], output[1])


        





    def manger(self, energie):

        result = self.energieActuel + energie
        self.nouritureManger += 1
    
        if result > self.energieMax :
            self.energieActuel = self.energieMax
        else :
            self.energieActuel = result
    


    def mutation(self,screenScale):
        self.vitesse = max(0.01, min(100, self.vitesse + (random.uniform(-0.2, 0.2))))
        self.taille =  max(2, min(20, self.taille + random.uniform(-0.2, 0.2)))
        self.vision = max(10, min(100, self.vision + (random.uniform(-0.2, 0.2))))
        self.position = (max(0, min(self.position[0] + random.uniform(-10, 10), screenScale[0])),
                        max(0, min(self.position[1] + random.uniform(-10, 10), screenScale[1])))
        
        copyBrain = self.brain.copy()
        self.brain = copyBrain.mutation()
        self.timeAlive = 0
        return self





    def regarder(self, arrayCreature, arrayNouriture):
        

        vision = []
   

        for creature in arrayCreature :
            if self == creature:
                continue
            if self.checkVisibiliter(creature) : 
                vision.extend([creature.position[0], creature.position[1], creature.taille])

        for nouriture in arrayNouriture :
            if self.checkVisibiliter(nouriture) : 
                vision.extend([nouriture.position[0], nouriture.position[1], nouriture.energie])
        
        return vision



    

    def checkVisibiliter(self, other):
        dx = self.position[0] - other.position[0]
        dy = self.position[1] - other.position[1]
        
        
        if abs(dx) > self.vision : return False
        if abs(dy) > self.vision : return False


        return True



