#!/usr/bin/env python3
"""birdsd: days a bag of bird seed will last."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: bag_kg, grams_per_day."""
    return int(a*1000//b)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: birdsd.py bag_kg grams_per_day")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "days")
