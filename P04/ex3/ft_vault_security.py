#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_vault_security.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: gabrlee <gabrlee@student.42singapore.sg>   +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/29 10:14:51 by gabrlee           #+#    #+#             #
#    Updated: 2027/01/02 17:35:35 by gabrlee          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def secure_archive(filename: str, action: int | str = 0,
                   content: str = "") -> tuple[bool, str]:
    try:
        if (action in (0, "0")):
            with open(filename) as f:
                return (True, f.read())
        elif (action in (1, "1")):
            with open(filename, "w") as f:
                f.write(content)
            return (True, "Content successfully written to file")
        else:
            return (False, f"Unknown action: {action}")
    except OSError as e:
        return (False, str(e))


def test_secure_archive() -> None:
    print("\nUsing'secure_archive' to read from a nonexistent file:")
    print(secure_archive("not/existing/file", 0, ""))
    print("\nUsing'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd", 0, ""))
    print("\nUsing'secure_archive' to read from a regular file:")
    print(result := secure_archive(
        "/Users/gabriellee/Documents/42CC_Python/P04/ex0/"
        "ancient_fragment.txt", 0, ""))
    print("\nUsing'secure_archive' to write previous content to a new file:")
    try:
        print(secure_archive("new_file", 1, result[1]))
    except TypeError as e:
        print(False, str(e))


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")
    test_secure_archive()
