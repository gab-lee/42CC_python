#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_different_errors.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: gabrlee <gabrlee@student.42singapore.sg>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2029/10/02 00:00:00 by                     #+#    #+#            #
#   Updated: 2026/11/30 11:15:14 by gabrlee            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def garden_operations(operation_number: int) -> None:
    try:
        if (operation_number == 0):
            _ = int("abc")
        elif (operation_number == 1):
            _ = 1 / 0
        elif (operation_number == 2):
            with open("/non/existent/file") as f:
                f.read()
        elif (operation_number == 3):
            _ = "hello" + 42  # type: ignore[operator]
    except ValueError as e:
        print(f"Caught ValueError: {e}")
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}")
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: {e}")
    except TypeError as e:
        print(f"Caught TypeError: {e}")
    else:
        print("Operation completed successfully")


def test_error_types() -> None:
    print("Testing operation 0...")
    garden_operations(0)
    print("Testing operation 1...")
    garden_operations(1)
    print("Testing operation 2...")
    garden_operations(2)
    print("Testing operation 3...")
    garden_operations(3)
    print("Testing operation 4...")
    garden_operations(4)
    print("\nAll error types tested succesffully!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
