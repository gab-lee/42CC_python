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

ACHIEVEMENTS = [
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


def gen_player_achievements() -> set[str]:
    return set(random.sample(ACHIEVEMENTS, random.randint(6, 10)))


class Player:
    def __init__(self, name: str) -> None:
        self.name = name
        self._ach: set[str] = set()

    def add_ach(self, ach: set[str]) -> None:
        self._ach = ach

    def show_ach(self) -> None:
        print(f"Player {self.name}: {self._ach}")

    def get_ach(self) -> set[str]:
        return self._ach


class Tracker:
    def __init__(self) -> None:
        self.players: list[Player] = []

    def new_player(self, name: str) -> None:
        self.players += [Player(name)]

    def fill_ach(self) -> None:
        for p in self.players:
            p.add_ach(gen_player_achievements())

    def show_player_ach(self) -> None:
        for p in self.players:
            p.show_ach()

    def ach_analysis(self) -> None:
        all_ach: set[str] = set()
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
            missing = set(ACHIEVEMENTS).difference(p.get_ach())
            print(f"{p.name} is missing: {missing}")


def test_tracker() -> None:
    tracker = Tracker()
    for p in ["Alice", "Bob", "Charlie", "Dylan"]:
        tracker.new_player(p)
    tracker.fill_ach()
    tracker.show_player_ach()
    print("")
    tracker.ach_analysis()


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    test_tracker()
