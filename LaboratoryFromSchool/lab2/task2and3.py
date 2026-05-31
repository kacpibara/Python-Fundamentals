student1 = {'index': 1000, 'name': 'John', 'surname': 'Doe'}
student2 = {'index': 1001, 'name': 'John', 'surname': 'Pork'}

student3 = {'index': 1002, 'name': 'Bob', 'surname': 'Smith'}

list_of_students = [student1, student2, student3] 
# print(list_of_students)

def add_student():
    index = int(input("Enter index: "))
    name = input("Enter name: ")
    surname = input("Enter surname: ")
    student = {'index': index, 'name': name, 'surname': surname}
    list_of_students.append(student)
    print("Student added successfully!")

def delete_student():
    index = int(input("Enter index of student to delete: "))
    for student in list_of_students:
        if student['index'] == index:
            list_of_students.remove(student)
            print("Student deleted successfully!")
            return
    print("Student not found!")

def show_all_students():
    for student in list_of_students:
        print(student)

def details_of_student():
    index = int(input("Enter index of student to show details: "))
    if index < 0 or index >= len(list_of_students):
        print("Invalid index!")
        return
    for student in list_of_students:
        if student['index'] == index:
            return f'Index: {student["index"]}, Name: {student["name"]}, Surname: {student["surname"]}'

def add_mark():
    marks = []
    grades = input("Enter marks separated by space: ")
    marks = grades.split(' ')
    marks = [int(mark) for mark in marks]
    if any(mark < 2 or mark > 5 for mark in marks):
        print("Invalid mark entered. Marks should be between 2 and 5.")
    else:
        average = sum(marks) / len(marks) if marks else 0
        print(f"Average mark: {average}")
        if 2 in marks:
            print("There is a failing mark (2) in the list.")

print("1. Add student")
print("2. Delete student")
print("3. Show all students")
print("4. Show details of a student")
print("5. Add marks and calculate average")

while(True):
    choice = input("Enter your choice: ")
    if(choice == '1'):
        add_student()
    elif(choice == '2'):
        delete_student()
    elif(choice == '3'):
        show_all_students()
    else:
        print("Invalid choice!")
        break  