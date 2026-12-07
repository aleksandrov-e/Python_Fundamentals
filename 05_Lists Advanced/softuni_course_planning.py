course_schedule = input().split(", ")

while True:
    command = input()

    if command == "course start":
        break

    data = command.split(":")
    event = data[0]
    course = data[1]

    if event == "Add":
        if course not in course_schedule:
            course_schedule.append(course)

    elif event == "Insert":
        index = int(data[2])
        if course not in course_schedule:
            course_schedule.insert(index, course)

    elif event == "Remove":
        if course in course_schedule:
            course_index = course_schedule.index(course)
            course_schedule.pop(course_index)

            if course_index < len(course_schedule):
                if course_schedule[course_index] == course + "-Exercise":
                    course_schedule.pop(course_index)

    elif event == "Swap":
        second_course = data[2]

        if course in course_schedule and second_course in course_schedule:
            first_index = course_schedule.index(course)
            second_index = course_schedule.index(second_course)

            first_exercise = course + "-Exercise"
            second_exercise = second_course + "-Exercise"

            has_first_exercise = first_exercise in course_schedule
            has_second_exercise = second_exercise in course_schedule

            
            course_schedule[first_index], course_schedule[second_index] = (
                course_schedule[second_index],
                course_schedule[first_index]
            )

       
            if has_first_exercise and has_second_exercise:
                first_exercise_index = course_schedule.index(first_exercise)
                second_exercise_index = course_schedule.index(second_exercise)

                course_schedule[first_exercise_index], course_schedule[second_exercise_index] = (
                    course_schedule[second_exercise_index],
                    course_schedule[first_exercise_index]
                )

            elif has_first_exercise:
                course_schedule.remove(first_exercise)
                new_index = course_schedule.index(second_course) + 1
                course_schedule.insert(new_index, first_exercise)

            elif has_second_exercise:
                course_schedule.remove(second_exercise)
                new_index = course_schedule.index(course) + 1
                course_schedule.insert(new_index, second_exercise)

    elif event == "Exercise":
        exercise = course + "-Exercise"

        if course in course_schedule:
            course_index = course_schedule.index(course)

            if exercise not in course_schedule:
                course_schedule.insert(course_index + 1, exercise)
        else:
            course_schedule.append(course)
            course_schedule.append(exercise)

for i in range(len(course_schedule)):
    print(f"{i}. {course_schedule[i]}")