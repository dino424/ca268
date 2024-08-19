#!/bin/usr/env python3

def filter_star(d = None, rate = 0):
    if d is None:
        d = {}
    for x in d.keys():
        if len(d[x]) == rate:
            newd = {}
            newd[x] = d[x]
            return newd
    return "No result found!"

print(filter_star({
  'Luxury Chocolates': '*****',
  'Tasty Chocolates': '****',
  'Big Chocolates': '*****',
  'Generic Chocolates': '***'
}, 4))
