import numpy as np

height=[23.1, 32.1, 34.1, 21.1, 43.1, 23.1]
weight=[78,888,90,100,110,120]


np_height= np.array(height)
np_weight= np.array(weight)

np_height_in_metres= np_height* 3.281
print(np_height_in_metres)

print(np_height/np_weight)
my_list= [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
my_np= np.array(my_list)
print(my_np.ndim)
print(my_np.size)
print(my_np.shape)
print(my_np.dtype)

print(np.zeros(20))
print(np.ones(20))
print(np.ones((2,2)).ndim)
print(np.arange(1,10))
print(np.linspace(8,10,5))
