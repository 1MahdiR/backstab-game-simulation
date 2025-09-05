
from player import Player
from scenario import Scenario

p1 = Player("p1", 0.5, 0.6, 0.1, 0.2)
p2 = Player("p2", 0.5, 0.6, 0.1, 0.2)
p3 = Player("p3", 0.5, 0.6, 0.1, 0.2)
p4 = Player("p4", 0.5, 0.6, 0.1, 0.2)
p5 = Player("p5", 0.5, 0.6, 0.1, 0.2)

s1 = Scenario(5, [p1, p2, p3, p4, p5])

s1.run_scenario()