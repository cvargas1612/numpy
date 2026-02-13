import numpy as np

arr = np.array([1, 2, 3, 4, 5, 4, 4])

#encuentra el index donde se cumple la condicion
x = np.where(arr == 4)

print(x)


"""
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])

x = np.where(arr%2 == 0)

print(x)



arr = np.array([6, 7, 8, 9])

#donde deberia ser insertado
x = np.searchsorted(arr, 9)
print(x)

arr = np.array([6, 7, 8, 9])

x = np.searchsorted(arr, 7, side='right')

print(x)




"""