#!/usr/bin/env python3

class Test(object):
    def __init__(self, subject_name = "", correct_answers = None, pasing_mark = ""):
        if correct_answers is None:
            correct_answers = []
        self.subject_name = subject_name
        self.correct_answers = correct_answers
        self.pasing_mark = pasing_mark

paper1 = Test('Maths', ['1A', '2C', '3D', '4A', '5A'], '60%')
paper2 = Test('Chemistry', ['1C', '2C', '3D', '4A'], '75%')
paper3 = Test('Computing', ['1D', '2C', '3C', '4B', '5D', '6C', '7A'], '75%')

class Student(object):
    def __init__(self, name = ""):
        self.name = name

    def take_test(self, subject, ans = None):
        if ans is None:
            ans = []
        check = []
        i = 0
        for x in ans:
            if x in subject.correct_answers:
                check.append(x)
                i = i + 1
        result = (len(check) / len(subject.correct_answers)) * 100
        if result >= int(subject.pasing_mark[:2]):
            return ("passed")
        else:
            return("failed")

stu1 = Student('Tom')
print(stu1.take_test(paper2, ['1C', '2C', '3D', '4A']))
stu2 = Student('John')
print(stu2.take_test(paper1, ['1C', '2C', '3C', '4B', '5A']))
