courses = {}
command = input()
while command != "end":
    command = command.split(" : ")
    course_name = command[0]
    student = command[1]
    if course_name not in courses:
        courses[course_name] = []
        courses[course_name].append(student)
    else:
        courses[course_name].append(student)
    command = input()

for key, value in courses.items():
    print(f"{key}: {len(value)}")
    for student in value:
        print(f"-- {student}")
