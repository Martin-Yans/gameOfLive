
import numpy as np
import random


class brain():

    def __init__(self, input_size, hidden_size, output_size = 2):


        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size

        self.weight1 = np.random.randn(input_size, hidden_size)
        self.weight2 = np.random.randn(hidden_size, output_size)



    def forward(self, input_info):


        intermediate = np.tanh(np.dot(input_info, self.weight1))

        output = np.tanh(np.dot(intermediate, self.weight2))


        return output

    def copy(self):
        new_input = max(1, self.input_size + random.randint(-5, 5))
        new_hidden = max(1, self.hidden_size + random.randint(-5, 5))
        
        new = brain(new_input, new_hidden, self.output_size)
        
        
        '''        new.weight1 = np.random.randn(new_input, new_hidden) if new_input != self.input_size or new_hidden != self.hidden_size else np.copy(self.weight1)
        new.weight2 = np.random.randn(new_hidden, self.output_size) if new_hidden != self.hidden_size else np.copy(self.weight2)'''
        return new


    def mutation(self):
        self.weight1 += np.random.randn(*self.weight1.shape) * 0.1
        self.weight2 += np.random.randn(*self.weight2.shape) * 0.1
        return self