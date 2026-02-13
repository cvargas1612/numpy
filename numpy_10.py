#Recorriendo Arrays

import numpy as np
#1-D
arr = np.array([1, 2, 3])

for x in arr:
  print(x)


"""
#2-D
arr = np.array([[1, 2, 3], [4, 5, 6]])

#los arrays
for x in arr:
  print(x)

#los elementos de cada array
for x in arr:
  for y in x:
    print(y)
    
"""


"""
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

for x in arr:
  print(x)

for x in arr:
  for y in x:
    for z in y:
      print(z)
      
"""