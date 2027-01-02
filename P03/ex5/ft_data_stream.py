#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_stream.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 10:23:43 by gabrlee             #+#    #+#            #
#   Updated: 2026/12/01 10:24:47 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    players = ["Alice", "Bob", "Charlie", "Dylan"]
    actions = ["run", "eat", "sleep", "grab", "move", "swim"]
    while True:
        rand_player = random.sample(players, 1)[0]
        rand_action = random.sample(actions, 1)[0]
        yield (rand_player, rand_action)


def consume_event(
        events: list[tuple[str, str]]
) -> Generator[tuple[str, str], None, None]:
    while (events):
        consumed = random.sample(events, 1)[0]
        events.remove(consumed)
        yield consumed


if __name__ == "__main__":
    print ("=== Game Data Stream Processor ===")
    events = gen_event()
    for i in range(1000):
        player, action = next(events)
        print(f"Event {i}: Player {player} did action {action}")
    ten_events = []
    for _ in range(10):
        ten_events += [(next(events))]
    print(f"Built list of 10 events: {ten_events}")
    for consumed_event in consume_event(ten_events):
        print(f"Got event from list: {consumed_event}")
        print(f"Remains in list: {ten_events}")
