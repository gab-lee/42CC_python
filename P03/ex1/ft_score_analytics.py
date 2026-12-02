#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_score_analytics.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 10:22:46 by gabrlee             #+#    #+#            #
#   Updated: 2026/12/02 15:10:25 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


def player_score_analytics():
    print("=== Player Score Analytics ===")
    argc: int = len(sys.argv)
    if (argc == 1):
        print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
    else:
        scores = process_scores(sys.argv[1:])
        if (not scores):
            print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        else:
            summary_scores(scores)


def process_scores(argv: list[str]) -> list[int]:
    scores: list[int] = []
    for arg in argv:
        try:
            scores += [int(arg)]
        except ValueError:
            print(f"Invalid parameter {arg!r}")
    return (scores)


def summary_scores(scores: list[int]):
    n_players = len(scores)
    total_scores = sum(scores)
    print(f"Scores processed: {scores}")
    print(f"Total players: {n_players}")
    print(f"Total score: {total_scores}")
    print(f"Average score: {total_scores/n_players}")
    print(f"High score: {max(scores)}")
    print(f"Low score: {min(scores)}")
    print(f"Score range: {max(scores) - min(scores)}\n")


if __name__ == "__main__":
    player_score_analytics()
