math_students = {"Alice", "Bob", "Charlie", "David"}
physics_students = {"Bob", "David", "Eve", "Frank"}
cs_students = {"Alice", "Charlie", "Eve", "Grace"}

all_three = math_students & physics_students & cs_students
print(f"Все три курса: {all_three}")

only_one = set()
for student in math_students | physics_students | cs_students:
    count = (student in math_students) + (student in physics_students) + (student in cs_students)
    if count == 1:
        only_one.add(student)
print(f"Только один курс: {only_one}")

math_not_physics = math_students - physics_students
print(f"Математика но не физика: {math_not_physics}")

total = len(math_students | physics_students | cs_students)
print(f"Всего студентов: {total}")