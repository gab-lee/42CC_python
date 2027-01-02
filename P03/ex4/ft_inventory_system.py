#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_inventory_system.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 10:23:28 by gabrlee             #+#    #+#            #
#   Updated: 2026/12/01 10:24:47 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


class InventorySys:
    def __init__(self) -> None:
        self._inventory: dict[str, int] = {}

    def add_stuff(self, stuffs: list[str]) -> None:
        for stuff in stuffs:
            parts = stuff.split(":")
            if (len(parts) != 2):
                print(f"Error - invalid parameter {parts[0]!r}")
                continue
            if (parts[0] in self.get_items()):
                print(f"Redundant item {parts[0]!r} - discarding")
                continue
            try:
                qty = int(parts[1])
            except ValueError as e:
                print(f"Quantity error for {parts[0]!r}: {e}")
                continue
            self._inventory[parts[0]] = qty

    def get_inventory(self) -> str:
        return f"{self._inventory}"

    def get_items(self) -> list[str]:
        return list(self._inventory.keys())

    def get_qty(self) -> int:
        return (sum(list(self._inventory.values())))

    def get_inventory_stats(self) -> None:
        total_qty = self.get_qty()
        if (total_qty == 0):
            print("Inventory is empty - no stats available")
            return
        max_item = ""
        min_item = ""
        print("Total quantity of the "
              f"{len(self.get_items())} items: {total_qty}")
        for item, qty in self._inventory.items():
            print(f"Item {item} represents {round(qty * 100 / total_qty, 1)}%")
            if (max_item == "" or qty > self._inventory[max_item]):
                max_item = item
            if (min_item == "" or qty < self._inventory[min_item]):
                min_item = item
        print(f"Item most abundant: {max_item} "
              f"with quantity {self._inventory[max_item]}")
        print(f"Item least abundant: {min_item} "
              f"with quantity {self._inventory[min_item]}")


def test_inventory_sys() -> None:
    print("=== Inventory System Analysis ===")
    inventory = InventorySys()
    inventory.add_stuff(sys.argv[1:])
    print(f"Got inventory: {inventory.get_inventory()}")
    print(f"Item list: {inventory.get_items()}")
    inventory.get_inventory_stats()
    inventory.add_stuff(["magic_item:1"])
    print(f"Updated inventory: {inventory.get_inventory()}")


if __name__ == "__main__":
    test_inventory_sys()
