import numpy as np

print("--- 1. Array Creation ---")
a1 = np.array([1, 2, 3, 4, 5])
a2 = np.zeros((2, 3))
a3 = np.ones((3, 2))
a4 = np.full((2, 2), 7)
a5 = np.arange(0, 10, 2)
a6 = np.linspace(0, 1, 5)
a7 = np.random.rand(2, 2)
a8 = np.random.randint(1, 10, size=(2, 3))

print("1D Array:", a1)
print("Zeros:\n", a2)
print("Ones:\n", a3)
print("Full:\n", a4)
print("Arange:", a5)
print("Linspace:", a6)
print("Random Rand:\n", a7)
print("Random Randint:\n", a8)


print("\n--- 2. Array Attributes ---")
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("Shape:", matrix.shape)
print("Dimensions:", matrix.ndim)
print("Data Type:", matrix.dtype)
print("Total Size:", matrix.size)


print("\n--- 3. Indexing and Slicing ---")
arr = np.array([10, 20, 30, 40, 50])
print("Slice [1:4]:", arr[1:4])
print("Last element:", arr[-1])

matrix_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("Element at row 0, col 2:", matrix_2d[0, 2])
print("Entire column 1:", matrix_2d[:, 1])
print("Sub-matrix:\n", matrix_2d[0:2, 1:3])


print("\n--- 4. Boolean Indexing ---")
data = np.array([10, 15, 20, 25, 30])
mask = data > 20
print("Mask:", mask)
print("Filtered Data:", data[mask])


print("\n--- 5. Reshaping and Flattening ---")
r_arr = np.arange(1, 13)
reshaped = r_arr.reshape(3, 4)
print("Reshaped (3x4):\n", reshaped)
print("Flattened:", reshaped.flatten())


print("\n--- 6. Mathematical Operations ---")
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])
print("Element-wise Addition:", x + y)
print("Element-wise Multiplication:", x * y)
print("Dot Product:", np.dot(x, y))
sub_matrix = reshaped[:2, :3]
print("Matrix Multiplication:\n", sub_matrix @ sub_matrix.T)


print("\n--- 7. Statistical Functions ---")
stats_arr = np.array([[1, 2, 3], [4, 5, 6]])
print("Total Sum:", np.sum(stats_arr))
print("Sum along axis 0 (columns):", np.sum(stats_arr, axis=0))
print("Sum along axis 1 (rows):", np.sum(stats_arr, axis=1))
print("Mean:", np.mean(stats_arr))
print("Max:", np.max(stats_arr))
print("Min:", np.min(stats_arr))
print("Standard Deviation:", np.std(stats_arr))


print("\n--- 8. Broadcasting ---")
base_arr = np.array([[1, 2, 3], [4, 5, 6]])
scalar = 10
print("Scalar Broadcasting:\n", base_arr + scalar)
vector = np.array([10, 20, 30])
print("Vector Broadcasting:\n", base_arr + vector)