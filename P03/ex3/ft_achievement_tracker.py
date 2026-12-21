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
    def __init__(self, name: str):
        self.name = name
        self.achievements: set[str] = set()

    def add_achievement(self, achievement: str) -> None:
        self.achievements.add(achievement)

    def show_achievements(self):
        print(f"Player {self.name}: {self.achievements}")


class Tracker:
    def __init__(self):
        self.players = []
        self.achievements = []

    def new_player(self, name: str):
        self.players += [Player(name)]

    def show_player_achievements(self):
        for p in self.players:
            p.show_achievements()

    def achievement_analysis(self):
        temp = 1
        print(f"All distinct achievements: {temp}\n")
        print(f"Common achievements: {temp}\n")
        for p in self.players:
            print(f"Only {p.name} has: {temp}")
        print("")
        for p in self.players:
            print(f"{p.name} is missing: {temp}")


def gen_player_achievements():
    tracker = Tracker()
    for p in ["Alice", "Bob", "Charlie", "Dylan"]:
        tracker.new_player(p)
    tracker.achievements = []
    tracker.show_player_achievements()
    print("")
    tracker.achievement_analysis()


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    gen_player_achievements()
