from enum import Enum

from probability import Prob

class PlayerType(Enum):
    '''
    player types
    '''
    AWARE = ("A", "aware")
    UNAWARE = ("U", "unaware")
    NONE = ("N", "no type")

    def __init__(self, st, dt):
        self.st = st
        self.dt = dt

    def __repr__(self):
        return "PlayerType: %s" % self.st

    def __str__(self):
        return self.dt

class Player:
    '''
    player agents to play the game
    '''
    def __init__(
        self,
        name,
        skill_start,
        skill_end,
        dec_start,
        dec_end):

        self.name = name
        self.skill = Prob(skill_start, skill_end)
        self.decisive = Prob(dec_start, dec_end)
        self.score = 0
        self.type = PlayerType.NONE
        self.pod = 0 # probability of detection

    def get_skill(self):
        return self.skill.sample()

    def get_decisive(self):
        return self.decisive.sample()
    
    def get_score(self):
        return self.score
    
    def get_type(self):
        return self.type
    
    def get_pod(self):
        return self.pod

    def add_score(self, score):
        self.score += score
    
    def set_type(self, player_type):
        self.type = player_type
    
    def set_pod(self, pod):
        self.pod = pod
    
    def reset_score(self):
        self.score = 0
    
    def reset_type(self):
        self.type = Player.TYPE_NO_TYPE

    def reset_pod(self):
        self.pod = 0

class SmartPlayer(Player):
    pass # TODO: implement smart players to better analyse the game