import random

class creature:
    def __init__(self, vitesse, taille = 10, vision = 10, position = (0,0)):
        self.vitesse = vitesse
        self.energieMax = 5*taille
        self.energieActuel = self.energieMax
        self.taille = min(20, max(2, taille))
        self.vision = vision
        self.position = position
        self.timeAlive = 0


    def statCreature(self) :
        return ("la vitesse est de " + str(self.vitesse) 
        + " , l'energie max est de " + str(self.energieMax) 
        + " , l'energie actuel est de " + str(self.energieActuel) 
        + " , la taille est de " + str(self.taille) 
        + " , la vision est de " + str(self.vision) 
        + " , la position est de " + str(self.position)
        + " , le temps de vie est de " + str(self.timeAlive))


    def deplace(self, newDeplacement, screen):

        horizontalDeplacement = max(0, min(screen[0], self.position[0] + newDeplacement[0]))
        verticalDeplacement = max(0, min(screen[1], self.position[1] + newDeplacement[1]))

    
        deplacement_reel_x = abs(horizontalDeplacement - self.position[0])
        deplacement_reel_y = abs(verticalDeplacement - self.position[1])
        
        self.position = (horizontalDeplacement, verticalDeplacement)
        
        self.energieActuel -= ((deplacement_reel_x + deplacement_reel_y) * self.taille) * 0.1
        self.energieActuel = min(max(0.0, self.energieActuel), self.energieMax)


    def manger(self, energie):

        result = self.energieActuel + energie
    
        if result > self.energieMax :
            self.energieActuel = self.energieMax
        else :
            self.energieActuel = result
    


    def mutation(self,screenScale):
        self.vitesse = max(0.01, min(100, self.vitesse + (random.uniform(-0.2, 0.2))))
        self.taille =  max(2, min(20, self.taille + random.uniform(-0.2, 0.2)))
        self.vision = max(10, min(100, self.vision + (random.uniform(-0.2, 0.2))))
        self.position = (max(0, min(self.position[0] + random.randint(-10, 10), screenScale[0])),
                        max(0, min(self.position[1] + random.randint(-10, 10), screenScale[1])))
        return self

