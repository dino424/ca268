#!/usr/bin/env python3

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Linklist:
    def __init__(self):
        self.head = None

def add_even(L):
    for num in range(0, 100):
        if num % 2 == 0:
            new= Node(num)
            new.next = L.head
            L.head = new
linklist = Linklist()
print(add_even(linklist))
