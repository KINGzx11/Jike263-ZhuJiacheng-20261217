import numpy as np

a = np.array([[1, 2, 3], [4, 5, 6]])

#reshape

b = a.reshape(3, 2)

#切片

print(b)

print(a[:,0])#切片第一行

print(a[1,:])

  
  

#索引

arr = np.array([5, 15, 40, 80])

print(arr[(arr>10)&(arr<70)])

  

#可以进行数值运算和矩阵预算