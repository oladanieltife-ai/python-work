import numpy as np
array1=np.arange(10,30)
print(array1.ndim)
print(array1.shape)
print(array1.size)
print(array1.dtype)

matrix=np.array ([[1, 2, 3],
                  [4, 5, 6]])
print(matrix.shape)
print(matrix.size)
print(matrix.dtype)


zeros= np.zeros(10)
print(zeros.shape)
print(zeros.size)
print(zeros.dtype)

random= np.random.rand(10)
print(random.shape)
print(random.size)
print(random.dtype)
