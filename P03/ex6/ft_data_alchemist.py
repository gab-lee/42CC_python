#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_alchemist.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 10:23:54 by gabrlee             #+#    #+#            #
#   Updated: 2026/12/01 10:24:47 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random

if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")
    players = [
        'Alice', 'bob', 'Charlie', 'dylan', 'Emma',
        'Gregory', 'john', 'kevin', 'Liam'
    ]
    print(f"Initial list of players: {players}")
    players_upper = [p.capitalize() for p in players]
    print(f"New list with all names capitalized: {players_upper}")
    players_is_upper = [p.capitalize() for p in players if p == p.capitalize()]
    print(f"New list of capitalized names only: {players_is_upper}\n")
    score_dict = {p: random.randint(0, 1000) for p in players_upper}
    print(f"Score Dict: {score_dict}\n")
    score_avg = round(sum(score_dict.values()) / len(score_dict.keys()), 2)
    print(f"Score average is: {score_avg}")
    high_scores = {k: v for k, v in score_dict.items() if v > score_avg}
    print(f"High scores: {high_scores}")
