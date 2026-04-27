import random


class nouriture : 

    def __init__(self, energie, peremption):
        self.energie = energie
        self.taille = energie
        self.time = peremption
        self.position = (random.randint(0, 800), random.randint(0, 600))
    

    def grandir(self):
        if self.time <= 0 :
            return
        self.energie += 1
        self.taille = self.energie