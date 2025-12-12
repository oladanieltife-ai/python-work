import numpy as np
matrix=([[1, 2, 3],
         [4, 5, 6],
         [7, 8, 9]])
print(matrix[0])
print(matrix[-1])
print(matrix[1] [1])

matrix= np.array(matrix)
matrix= matrix * 3
print(matrix)

matrix=matrix + 10
print(matrix)

total_sum= sum(sum(row) for row in matrix)
print(total_sum)