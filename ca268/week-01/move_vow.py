#!/usr/bin/env python3

def move_vow(s):
    vowels = ["a","e","i","o","u"]
    vow = []
    con = []
    for i in s:
        if i.lower() in vowels:
            vow.append(i)
        else:
            con.append(i)
    return "".join(vow) + "".join(con)

