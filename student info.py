# main.py

from student import Marks

students_list = []

student1 = Marks(101, "kiara", {"Math": 70, "Science": 80, "English": 80})
student2 = Marks(102, "siddarth", {"Math": 82, "Science": 98, "English": 75})

students_list.append(student1)
students_list.append(student2)

print("Student Details:")
for student in students_list:
    details = student.get_details()
    print("ID:", details[0], "Name:", details[1], "Total Marks:", student.get_total())


print("\nTotal number of students:", len(students_list))

print("\nStudent Names:")
for student in students_list:
    print(student.get_details()[1])

print("\nID, Name and Total Marks:")
for student in students_list:
    details = student.get_details()
    print(details[0], details[1], student.get_total())

student1.marks["Computer"] = 89
print("\nAdded new subject to kiara.")

student2.marks["Math"] = 95
print("Updated Math marks for siddarth.")

print("\nSubjects of kiara:")
for subject in student1.marks:
    print(subject)

print("\nMarks of kiara:")
for subject in student1.marks:
    print(student1.marks[subject])

print("\nAverage Marks:")
for student in students_list:
    details = student.get_details()
    print(details[1], "Average:", student.get_average())

highest = students_list[0]
for student in students_list:
    if student.get_total() > highest.get_total():
        highest = student

print("\nStudent with Highest Total Marks:")
print(highest.get_details()[1], "Total:", highest.get_total())

print("\nStudent Names in Reverse Order:")
for i in range(len(students_list)-1, -1, -1):
    print(students_list[i].get_details()[1])
