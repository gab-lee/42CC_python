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

import random


class Player:
    def __init__(self, name: str):
        self.name = name
        self._ach: set[str] = set()

    def add_ach(self, ach: list[str]) -> None:
        self._ach = set(ach)

    def show_ach(self):
        print(f"Player {self.name}: {self._ach}")

    def get_ach(self) -> set[str]:
        return self._ach


class Tracker:
    def __init__(self):
        self.players = []
        self.ach = []

    def new_player(self, name: str):
        self.players += [Player(name)]

    def fill_ach(self):
        for p in self.players:
            p.add_ach(random.sample(self.ach, 5))

    def show_player_ach(self):
        for p in self.players:
            p.show_ach()

    def ach_analysis(self):
        all_ach = set()
        for p in self.players:
            all_ach = all_ach.union(p.get_ach())
        print(f"All distinct achievements: {all_ach}\n")

        common_ach = all_ach
        for p in self.players:
            common_ach = common_ach.intersection(p.get_ach())
        print(f"Common achievements: {common_ach}\n")

        for p in self.players:
            only_ach = p.get_ach()
            for q in self.players:
                if q is not p:
                    only_ach = \
                        only_ach.difference(only_ach.intersection(q.get_ach()))
            print(f"Only {p.name} has: {only_ach}")
        print("")

        for p in self.players:
            print(f"{p.name} is missing: {all_ach.difference(p.get_ach())}")


def gen_player_ach():
    tracker = Tracker()
    for p in ["Alice", "Bob", "Charlie", "Dylan"]:
        tracker.new_player(p)
    tracker.ach = [
                            "Crafting Genius",
                            "World Savior",
                            "Master Explorer",
                            "Collector Supreme",
                            "Untouchable",
                            "Boss Slayer",
                            "Strategist",
                            "Unstoppable",
                            "Speed Runner",
                            "Survivor",
                            "Treasure Hunter",
                            "First Steps",
                            "Sharp Mind",
                            "Hidden Path Finder",
                            ]
    tracker.fill_ach()
    tracker.show_player_ach()
    print("")
    tracker.ach_analysis()


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    gen_player_ach()
