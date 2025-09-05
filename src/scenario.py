import random
from math import ceil

from player import PlayerType, Player
from config import *

class Scenario:
    '''
    scenario implementation
    details:
        - number of players
        - leaderboard
        - game control flow
        - selecting random unaware players
        - voting
        - scoring system
    '''
    def __init__(self, number_of_players, players = list()):
        self.number_of_players = number_of_players
        if players:
            self.players = players.copy()
        else:
            pass # TODO: add random players
        
    def get_leaderboard(self):
        leaderboard = dict()
        for player in self.players:
            leaderboard[player.name] = player.score
        return leaderboard
    
    def get_players(self):
        return self.players

    def run_scenario(self):
        game_loop = True
        while game_loop: # game loop
            
            # select player to be 'unaware'
            players = self.players.copy()
            unaware_player = random.choice(players)
            players.remove(unaware_player)

            # assigning roles
            for player in players:
                player.type = PlayerType.AWARE
            unaware_player.type = PlayerType.UNAWARE

            # At this point the unaware player will pick an answer,
            # which will have a 'Probability of Detection' (PoD).
            # This will be randomized for every unaware player in every
            # round between 0.1, and 0.9
            # Every aware player might pick an answer that has a PoD in
            # (0.9, 1).
            # If an aware player decides to deceive a other aware players
            # his/her answer will have a PoD between (0.4, 0.6).
            
            pod_unaware = random.uniform(0.1, 0.9)
            unaware_player.set_pod(pod_unaware)

            for player in players:
                deception_prob = player.get_decisive()
                pod_aware = 0
                if random.random() < deception_prob: # If player decides to deceive
                    pod_aware = random.uniform(0.4, 0.6)
                else: # If player decides to give an honest answer
                    pod_aware = random.uniform(0.9, 1)
                player.set_pod(pod_aware)

            # Now each aware player needs to calculate the probability of other players'
            # answers and randomly decide one player to vote out as the unaware player.

            for player in players:
                skill = player.get_skill()

                all_players = players.copy()
                all_players.remove(player)
                all_players.append(unaware_player)

                player_prob = list()

                for player_j in all_players:
                    selection_probability = (1 - player_j.pod) * (1 + skill * 0.1)
                    player_prob.append([player_j, selection_probability, 0])
                
                while player_prob:
                    for i in player_prob:
                        if random.random() < i[1]:
                            i[2] = 1
                        else:
                            i[2] = 0
                    
                    for i in player_prob:
                        if i[2] == 0:
                            player_prob.remove(i)
                    
                    if not player_prob:
                        random_player = random.choice(all_players)
                        player.set_vote(random_player)
                    
                    if len(player_prob) == 1:
                        player.set_vote(player_prob[0][0])
                        break
                
            # All votes from all aware players have been submitted.
            # Now the votes will be revealed and scores will be added to players.

            player_votes = list()
            unaware_player_detected = False

            for player in players:
                player_vote = player.get_vote()
                if player_vote is unaware_player:
                    player.add_score(2)
                player_vote.add_vote_against()

            if unaware_player.get_votes_against() == 0:
                unaware_player.add_score(3)

            # Now we add -1 points to aware players who deceived half of the players
            
            for player in players:
                if player.get_votes_against() >= ceil(len(players) / 2):
                    player.add_score(-1)
            
            print(self.get_leaderboard()) # TODO

            # Check the game loop

            for player in self.players:
                if player.get_score() >= GOAL_SCORE:
                    game_loop = False
            
