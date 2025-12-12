import numpy as np
data= np.array([5, 10, 15, 20, 25])
data_np= np.array(data)

data_np= data_np + 5
print(data_np)

data_np= data_np * 2
print(data_np)

data_np= np.square(data_np)
print(data_np)

max_value= np.max(data_np)
print(max_value)

percentage= (data_np/max_value) * 100
print(percentage)






