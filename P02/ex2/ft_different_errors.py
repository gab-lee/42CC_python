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

    if (operation_number == 0):
        _ = int("abc")
    elif (operation_number == 1):
        _ = 1 / 0
    elif (operation_number == 2):
        with open("/non/existent/file") as f:
            f.read()
    elif (operation_number == 3):
        _ = "hello" + 42
    else:
        print("Operation completed successfully")


def test_error_types() -> None:
    for i in [0, 1, 2, 3, 4]:
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as e:
            print(f"Caught multiple errors: {e}")
    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
