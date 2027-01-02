#!usr/bin/env python3
# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_ancient_text.py                                 :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gabrlee <gabrlee@student.42singapore.sg    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2027/01/02 12:12:43 by gabrlee           #+#    #+#              #
#    Updated: 2027/01/02 12:12:44 by gabrlee          ###   ########.sg        #
#                                                                              #
# **************************************************************************** #

import sys


def archive_recovery():
    print("=== Cyber Archives Recovery ===")
    file_name = sys.argv[1]
    try:
        print(f"Accessing file {file_name!r}")
        f = open(file_name)
    except OSError as e:
        print(f"Error opening file {file_name!r}: {e}")
    else:
        content = f.read()
        print("---\n\n" + content, end="\n\n---\n")
        f.close()
        print(f"File {file_name!r} closed.")


if __name__ == "__main__":
    if (len(sys.argv)) == 1:
        print("Usage: ft_ancient_text.py <file>")
    else:
        archive_recovery()