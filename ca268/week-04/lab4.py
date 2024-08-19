#diana eze
#22411894

#q1

def sum_q1(n):
    if n == 0:
        return 0
    else:
        return n + sum_q1(n - 1)

#2
def reverse(s):
    s = str(s)
    if len(s) == 0:
        return s
    else:
        return reverse(s[1: ]) + s[0]
#3
def reverse(s):
    if len(s) == 0:
        return s
    else:
        return reverse(s[1: ]) + s[0]
#4
def reverse(l):
    if len(l) == 1:
        return l
    else:
        return reverse(l[1:]) + [l[0]]
#5
def product(m, n):
    if n == 0:
        return 0
    else:
        return m + product(m, n -1)

#6
def recur(n, m = 0):
    if m * (m + 1) < n:
        return recur(n, m+1)
    else:
        return m * (m+1) == n

#7

def count(s):
   if s == "":
      return 0
   return 1 + count(s[1:])
