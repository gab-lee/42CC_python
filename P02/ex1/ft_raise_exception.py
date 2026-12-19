#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_raise_exception.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2029/10/02 00:00:00 by                     #+#    #+#            #
#   Updated: 2026/11/30 10:53:16 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    if (temp < 0):
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    elif (temp > 40):
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    return (int(temp_str))


def test_temperature() -> None:
    for test_input in ["25", "abc", "100", "-50"]:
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
