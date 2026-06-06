import numpy as np
print("Math Pyshics Chemistry")
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15], [16, 17, 18], [19, 20, 21], [22, 23, 24], [25, 26, 27], [28, 29, 30]   ])
print(arr[:,1])

print(arr[2,:])

print("summed by 5 ",arr[:,:] + 5)

avgofchemistry = np.mean(arr[:,2])
print("Average of chemistry is ",avgofchemistry)