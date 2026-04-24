import numpy as np

arr=np.array([[2.5,3.7,3.8],[2.4,2.9,3.7],[3.98,2.1,2.7]])
# filtered_arr=arr[(arr>2.5 )& (arr<=3.5)]
# print(filtered_arr)
# a2=np.arange(50)
# print(a2)
# a5=a2.reshape(5,5,2)
# print(a5)
# a7=a5.flatten()
# print(a7)
# a8=np.ones(10)
# print(a8)
print("max:-",arr.min(axis=0))
print("Sum at 0 axis",arr.sum(axis=0))
print("min:-",arr.max())
print("mean:-",arr.mean())
print("Standard Deviartion:-",arr.std())
print("Variance:-",arr.var())
print("Square root:-",np.sqrt(arr))
print(arr[0][1])
print(arr[0][2])
print(arr[1][1])
print(arr[1][2])
print(arr[0:2,1:3])


