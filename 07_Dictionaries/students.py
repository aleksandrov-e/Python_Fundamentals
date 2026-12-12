text = input()
students_dict = {}

while ":" in text:
    student_info = text.split(":")
    name = student_info[0]
    student_id = student_info[1]
    course = student_info[2]

    if course not in students_dict:
        students_dict[course] = {}

    students_dict[course][name] = student_id

    text = input()

searched_course = text.replace("_", " ")

if searched_course in students_dict:
    for name, student_id in students_dict[searched_course].items():
        print(f"{name} - {student_id}")