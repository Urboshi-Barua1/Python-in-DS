import numpy as np

marks = np.array(
    [72, 85, 49, 90, 67, 55, 38, 76, 81, 60, 45, 88]
)

dimension = marks.ndim
shape = marks.shape
data_type = marks.dtype

print("\nNumber of dimensions:", dimension)
print("Shape:", shape)
print("Data type:", data_type)

mean = np.mean(marks)
maximum = np.max(marks)
minimum = np.min(marks)
standard_dev = np.std(marks)

print(f"Mean: {mean:.2f}")
print("Maximum:", maximum)
print("Minimum:", minimum)
print(f"Standard deviation: {standard_dev:.2f}")

selected = marks[marks >= 60]
print("All marks greater than or equal to 60:", selected)

below_50 = np.sum(marks < 50)
print("Number of marks below 50:", below_50)

matrix = marks.reshape(3, 4)
print("3 x 4 Matrix:")
print(matrix)

row_sums = np.sum(matrix, axis=1)
print("Sum of each row:", row_sums)