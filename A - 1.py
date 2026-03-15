import numpy as np

data_type = [('name','S15'), ('class',int), ('roll', int)]

studDetails = [
('Samarsh',5,32),
('Aryan',5,21),
('Ayush',5,42),
('Sanjay',5,11)]

stud = np.array(studDetails, dtype = data_type)
print("Original Array:")
print(stud)
print("Sorting with Roll number")
print(np.sort(stud, order='roll'))
