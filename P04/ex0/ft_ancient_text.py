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

argc = len(sys.argv)

if __name__ == "__main__":
	if (argc) == 1:
		print("Usage: ft_ancient_text.py <file>")