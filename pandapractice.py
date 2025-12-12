from operator import truediv

import numpy as np
my_list=[1,2,3,4,5,6,7,8,9,10]
my_np= np.array(my_list)
my_np [my_np>5]=0
print(my_np)



new_list=[ 20,30,40,50,60,70,80,90,100]
new_np= np.array(new_list)
is_bolu_a_girl= True
mask= new_np>50
print(mask)
random_np=np.random.randint(low=0 ,high=100,size=100)
mean= random_np.mean()
median= np.median(random_np)
print(random_np)
print(mean)
print(median)


shape_np=np.arange(12)
print(shape_np)
new_shape=shape_np.reshape(4,3)
print(new_shape)
flat= new_shape.flatten()
print(new_shape)
print(flat)


matrix= np.arange(9).reshape(3,3)
scalars= np.array([2,50,70])
print(matrix)
print(scalars)
result= matrix * scalars
print(result)

def is_sodoku_valid(grid):
    correct= set(range(1,100))
    for row in grid:
        if set(row)!= correct:
            return False
        for col in grid.T:
            if set(col)!= correct:
                return False
        return True

matrix = np.random.randint(1,9)
size=(9,9)
print(matrix)
is_valid= is_sodoku_valid(matrix)
print(is_valid)
