class creature:
    def __init__(self, vitesse, energieMax = 100, energieActuel = 50, taille = 10, vision = 10, position = (0,0)):
        self.vitesse = vitesse
        self.energieMax = energieMax
        self.energieActuel = energieActuel
        self.taille = taille
        self.vision = vision
        self.position = position


    def statcreature(self) :
        return ("la vitesse est de " + str(self.vitesse) 
        + " , l'energie max est de " + str(self.energieMax) 
        + " , l'energie actuel est de " + str(self.energieActuel) 
        + " , la taille est de " + str(self.taille) 
        + " , la vision est de " + str(self.vision) 
        + " , la position est de " + str(self.position))


    def deplace(self, newDeplacement):

        self.position = (self.position[0] + newDeplacement[0], self.position[1] + newDeplacement[1])
        self.energieActuel -= ((newDeplacement[0] + newDeplacement[1]) * self.taille) * 0.1
        self.energieActuel = min(max(0.0, self.energieActuel), self.energieMax)



    def manger(self, energie):

        result = self.energieActuel + energie
    
        if result > self.energieMax :
            self.energieActuel = self.energieMax
        else :
            self.energieActuel = result
    




