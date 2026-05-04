import random


class nouriture : 

    def __init__(self, energie, peremption):
        self.energie = energie
        self.time = peremption
        self.position = (random.randint(0, 800), random.randint(0, 600))
    

    def grandir(self):
        if (self.time != None and self.time <= 0) or self.energie + 1 > 20 :
            return
        self.energie += 1
        self.taille = self.energie