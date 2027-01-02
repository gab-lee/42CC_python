#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    loading.py                                         :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: gabrlee <gabrlee@student.42singapore.sg>   +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2027/01/02 18:31:47 by gabrlee           #+#    #+#             #
#    Updated: 2027/01/02 18:31:47 by gabrlee          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #
import importlib
import sys
from importlib import metadata

DEPENDENCIES = {
    "pandas": "Data manipulation",
    "numpy": "Numerical computation",
}


def check_dependencies() -> bool:
    print("REAGENT STATUS: Loading reagents...")
    print("Checking dependencies:")
    installed = True
    for name, purpose in DEPENDENCIES.items():
        try:
            importlib.import_module(name)
            version = metadata.version(name)
            print(f"[OK] {name} ({version}) - {purpose} ready")
        except ImportError:
            print(f"[MISSING] {name} - {purpose} unavailable")
            installed = False
    return installed


def print_pip_vs_poetry() -> None:
    print("pip vs Poetry:\n"
          "requirements.txt declares what to install; "
          "pip resolves it at install time.\n"
          "pyproject.toml declares the same constraints, "
          "and Poetry pins the resolved\n"
          "versions in poetry.lock so every install is identical.")


if __name__ == "__main__":
    installed = check_dependencies()
    print_pip_vs_poetry()
    if installed:
        print("All reagents present and accounted for.")
    else:
        print("Some reagents are missing. Install them with:")
        print("pip install -r requirements.txt")
        print("or")
        print("poetry install")
        sys.exit(1)
