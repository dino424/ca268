#!/usr/bin/env python3

class Memories(object):
    def __init__(self, name ="", age = 0, salary = 0):
        self.name = name
        self.age = age
        self.salary = salary

    def __str__(self):
        return (f"{self.name} {self.age} {self.age}")

    def remember(self, data):
        try:
            return getattr(self, data)
        except:
            return False
