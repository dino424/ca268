mat = [[1, 2, 3], [1, 1, 1], [5, 7, 8]]
add = 0
for i in range(len(mat)):
    for j in range(len(mat[0])):
        add += mat[i][j]
print(add)

#time complextity is n^2 as it performs a linear operions in the the inner loop ansd the outuer loop goes arounfd n times
