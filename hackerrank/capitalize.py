#!/bin/python3

import math
import os
import random
import re
import sys


# Complete the solve function below.
def solve(s):
    if len(s) < 0 or len(s) > 100:
        raise Exception("Invalid name length.")
    s = s.strip()
    answer = []
    old_and_new_names = []
    for name in re.split(r'\s+',s):
        if not name:
            continue
        new_name = list(name)
        print(new_name)
        new_name[0] = new_name[0].upper()
        new_name = "".join(new_name)
        print(new_name)
        old_and_new_names.append([name, new_name])
    print(old_and_new_names)
    for name in old_and_new_names:
        old_name, new_name = name
        print(old_name, new_name)
        s = s.replace(old_name, new_name)
    return s
        

if __name__ == '__main__':

    s = input()

    result = solve("q w e r t y u i o p a s d f g h j  k l z x c v b n m Q W E R T Y U I O P A S D F G H J  K L Z X C V B N M")

    print(result)