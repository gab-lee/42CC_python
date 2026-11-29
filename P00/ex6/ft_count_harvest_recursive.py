# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: gabrlee <gabrlee@student.42singapore.sg    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/29 09:48:16 by gabrlee           #+#    #+#             #
#    Updated: 2026/11/29 10:04:58 by gabrlee          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def ft_count_harvest_recursive() -> None:
    harvest = int(input("Days until harvest: "))
    helper(0, harvest)


def helper(days: int, harvest: int) -> None:
    if (days == harvest):
        print("Harvest time!")
    else:
        print(f"Day {days + 1}")
        helper(days + 1, harvest)
