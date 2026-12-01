#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_command_quest.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 10:24:25 by gabrlee             #+#    #+#            #
#   Updated: 2026/12/01 10:52:35 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


def test_args():
    print(f"Program name: {sys.argv[0]}")
    argc = len(sys.argv)
    if (argc == 1):
        print("No arguments provided!")
    else:
        print(f"Arguments received: {argc - 1}")
        for i in range(argc - 1):
            print(f"Argument {i + 1}: {sys.argv[i + 1]}")
    print(f"Total arguments: {argc}")


if __name__ == "__main__":
    print("=== Command Quest ===")
    test_args()

