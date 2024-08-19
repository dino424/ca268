n = 110

def recur(n, m = 0):
    if m * (m + 1) < n:
        return recur(n, m+1)
    else:
        return m * (m+1) == n

print(recur(31))
