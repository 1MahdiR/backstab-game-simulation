import random

class Prob:
    '''
    probability range
    '''
    def __init__(self, start, end):
        self.start = start
        self.end = end
    
    def sample(self):
        return random.uniform(self.start, self.end)