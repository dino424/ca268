#!/usr/bin/env python3

def histogram(l = None, s = ""):
    if l is None:
        l = []
    for x in l:
        print(f"{s * x}")
