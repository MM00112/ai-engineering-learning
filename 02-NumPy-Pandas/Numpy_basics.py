
# ====================
# - NUMPY BASICS
# ====================
import numpy as np

my_list = [1,2,3,4,5,6]
numbers = np.array([1,2,4,5,6])
print(numbers *2)
print(my_list *2)
a = np.array([
    [1,2,3],
    [4,5,6]
              ])
print(a)
print(type(a))
print(a.ndim)
print(a.shape)
b = np.array([
    [[1,2,3],[4,5,6]],
    [[4,5,6],[7,8,9]]
])
print(b)

a = np.array([
    [1,2,3,4],
    [5,6,7,8]
])
b = np.array([
    [1,2,3,4],
    [5,6,7,8]
])
print(a[1])
print(a[0][1])
print(a[-1][-1])
print(a[1,0])
print(a[0:3,0:4])
print(a+b)
print(a >= 5)
print(np.sum(a))
print(np.max(a))
c = np.zeros((2,3))
print(c)
c = np.ones((2,3))
print(c)
a = np.arange(1,10,2)
print(a)
d = np.linspace(0,10,5)
print(d)
grades = np.array([10,20,30,40,50,60,70,0,4])
passed = grades[grades >= 50]
print(passed)


grades = np.array([
    [85, 90, 78],
    [60, 75, 80],
    [95, 92, 88],
    [40, 55, 65]
])
print("Grades:")

print(grades)
print("Dimensions:", grades.ndim)
print("Shape:", grades.shape)
print("Total grades:", grades.size)

student_averages = np.mean(grades, axis=1)
print("Student averages:", student_averages)
print("Highest grade:", np.max(grades))
print(" Lowest grade:", np.min(grades))

passed_students = student_averages[student_averages >= 70]
print("Passing averages:", passed_students)

flat_grades = grades.reshape(2, 6)
print("Reshaped grades:")

print(flat_grades)

# ====================
# VECTORS AND MATRICES
# ====================

a =np.array([1,2,3])
b = np.array([4,5,6])
print(a)
print(b)
print(a+b)
print(a-b)
print(a*b)
print(np.dot(a,b))
print(np.matmul(a,b))
print(a + 10)
print(np.sqrt(a))
print(a @ b)

# ====================
# MATRIX OPERATIONS
# ====================
A = np.array([[1,2],[3,4]])
B = np.array([[5,6],[7,8]])
print(A + B)
print(A - B)
print(A * B)
print(A @ B)
print(np.matmul(A,B))

a = np.array([[1,2,3],
              [4,5,6],
              ])
b = np.array([[1,2,3],
              ])
print(a.shape)
print(b.shape)
print(a + b)
print(np.sum(a, axis=0))
print(np.sum(b, axis=1))


