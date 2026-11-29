# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_seed_inventory.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: gabrlee <gabrlee@student.42singapore.sg    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/29 09:48:16 by gabrlee           #+#    #+#             #
#    Updated: 2026/11/29 10:04:58 by gabrlee          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if (unit == "packets"):
        print(f"{seed_type.capitalize()} seeds: {quantity} packets available")
    elif (unit == "grams"):
        print(f"{seed_type.capitalize()} seeds: {quantity} grams total")
    elif (unit == "area"):
        print(f"{seed_type.capitalize()} seeds: "
              f"covers {quantity} square meters")
    else:
        print("Unknown unit type")
