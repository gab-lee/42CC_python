#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_stream_management.py                            :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: gabrlee <gabrlee@student.42singapore.sg>   +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2027/01/02 16:53:07 by gabrlee           #+#    #+#             #
#    Updated: 2027/01/02 17:35:35 by gabrlee          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


import sys


def archive_recovery() -> None:
    print("=== Cyber Archives Recovery ===")
    file_name = sys.argv[1]
    try:
        print(f"Accessing file {file_name!r}")
        f = open(file_name)
    except OSError as e:
        print(f"[STDERR] Error opening file {file_name!r}: {e}",
              file=sys.stderr)
    else:
        content = f.read()
        print("---\n\n" + content, end="\n\n---\n")
        f.close()
        print(f"File {file_name!r} closed.")
        content = transform_data(file_name)
        save_to_file(content)


def transform_data(file_name: str) -> str:
    print("\nTransform data:")
    f = open(file_name)
    content = ""
    print("---\n")
    for line in f.read().splitlines():
        print(line + "#")
        content += line + "#\n"
    print("\n\n---")
    f.close()
    return (content)


def save_to_file(content: str) -> None:
    print("Enter new file name (or empty): ", end="", flush=True)
    new_file_name = sys.stdin.readline().rstrip("\n")
    if (not new_file_name):
        print("Not saving Data")
    try:
        f = open(new_file_name, "w")
    except OSError as e:
        print(f"[STDERR] Error opening file {new_file_name!r}: {e}",
              file=sys.stderr)
        print("Data not saved/")
    else:
        print(f"Saving data to {new_file_name!r}")
        f.write(content)
        f.close()
        print(f"Data saved in file {new_file_name!r}\n")


if __name__ == "__main__":
    if (len(sys.argv)) == 1:
        print("Usage: ft_ancient_text.py <file>")
    else:
        archive_recovery()
