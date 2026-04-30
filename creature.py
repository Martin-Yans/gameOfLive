class creature:
    def __init__(self, vitesse, taille = 10, vision = 10, position = (0,0)):
        self.vitesse = vitesse
        self.energieMax = 5*taille
        self.energieActuel = self.energieMax
        self.taille = min(20, max(2, taille))
        self.vision = vision
        self.position = position


    def statcreature(self) :
        return ("la vitesse est de " + str(self.vitesse) 
        + " , l'energie max est de " + str(self.energieMax) 
        + " , l'energie actuel est de " + str(self.energieActuel) 
        + " , la taille est de " + str(self.taille) 
        + " , la vision est de " + str(self.vision) 
        + " , la position est de " + str(self.position))


    def deplace(self, newDeplacement, screen):

        horizontalDeplacement = max(0, min(screen[0], self.position[0] + newDeplacement[0]))
        verticalDeplacement = max(0, min(screen[1], self.position[1] + newDeplacement[1]))
        self.position = ( horizontalDeplacement, verticalDeplacement)
        self.energieActuel -= ((horizontalDeplacement + verticalDeplacement) * self.taille) * 0.1
        self.energieActuel = min(max(0.0, self.energieActuel), self.energieMax)



    def manger(self, energie):

        result = self.energieActuel + energie
    
        if result > self.energieMax :
            self.energieActuel = self.energieMax
        else :
            self.energieActuel = result
    




