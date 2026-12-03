import numpy as np
# Array is a type of list containing elements of a single type
data_type = [('name', 'S15'), ('class', int), ('height', float)]
students_details = [('James', 5, 48.5), ('Nail', 6, 52.5),('Paul', 5, 42.10), ('Pit', 5, 40.11)]

# Create a structured array
students=np.array(students_details,dtype=data_type)
print("Original array:")
print(students)
#sorting an array
print("sort by height")
print(np.sort(students, order='height'))