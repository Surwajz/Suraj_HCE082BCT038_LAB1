#Create a dictionary for a student with keys name, roll, and marks. Print each key and value using .items).

student = {"name": "Suraj", "roll": 38, "marks": 50} #key : values

for key, val in student.items():
    print(key, ":", val)