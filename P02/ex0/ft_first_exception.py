#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_first_exception.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2029/10/01 00:00:00 by                     #+#    #+#            #
#   Updated: 2026/11/30 10:47:19 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def input_temperature(temp_str: str) -> int:
    return (int(temp_str))


def test_temperature() -> None:
    for test_input in ["25", "abc"]:
        try:
            temp = (test_input)
            print(f"Input data is {test_input!r}")
            input_temperature(test_input)
        except ValueError as e:
            print(f"Caught error: {e}\n")
        else:
            print(f"Temperature is now {test_input}°C\n")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    test_temperature()
