import numpy as np
data_type=[('name','S15',),('Grade',int),('height',float)]
student_details=[('James',10,150.3),('Deborah',6,145.32),('Paul',12,165.0)]

student=np.array(student_details,dtype=data_type)
print(f"Original Array:\n {student}")
print(f"Sorted by Grade:\n {(np.sort(student,order='Grade'))}")
print(f"Sorted by Height:\n {(np.sort(student,order='height'))}")

