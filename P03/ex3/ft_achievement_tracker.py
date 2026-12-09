#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_achievement_tracker.py                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 10:23:17 by gabrlee             #+#    #+#            #
#   Updated: 2026/12/02 17:15:32 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Player:
    def __init__(self, name):
        self.name = name
        self.achievements = {}

    def show_achievements(self):
        print(f"Player {self.name}: {self.achievements}")


class Tracker:
    def __init__(self):
        self.players = []

    def show_player_achievements(self):
        for player in self.players:
            player.show_achievements()


    def achievement_analysis(self):
        pass

def gen_player_achievements():
    tracker = Tracker
    #fill players
    #fill achievements
    tracker.show_player_achievements()
    tracker.achievement_analysis()

if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
