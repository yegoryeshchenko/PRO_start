from persons import Person, Student, Teacher, Administrator
from prototype import TrainingGroup, CourseTemplate, StudyPlan


person = Person(
    "Ivan", "Petrenko", 30, "ivan@email.ua"
)

student1 = Student(
    "Ivan", "Petrenko", 25, "ivan@gmail.com",
    101, ["Python", "SQL"], 95.5
)

student2 = Student(
    "Alex", "Smith", 27, "alex@gmail.com",
    101, ["Python", "SQL"], 80.0
)

teacher1 = Teacher(
    "John", "Smith", 40, "john@gmail.com",
    "Python", 10, 45.5
)

teacher2 = Teacher(
    "Mark", "Brown", 35, "mark@gmail.com",
    "SQL", 5, 35.0
)

administrator = Administrator(
    "Anna", "Brown", 35, "anna@gmail.com",
    "Manager", 3
)


# Test string representation
print(person)
print(student1)
print(student2)
print(teacher1)
print(teacher2)
print(administrator)


# Compare students
print(student1 > student2)
print(student1 < student2)
print(student1 == student2)


# Compare teachers
print(teacher1 > teacher2)
print(teacher1 < teacher2)
print(teacher1 == teacher2)


# Test Prototype
group = TrainingGroup(
    101, [student1, student2], ["Python", "SQL"]
)

cloned_group = group.clone()

cloned_group.group_number = 102
cloned_group.courses.append("Docker")

print(group.group_number)
print(group.courses)

print(cloned_group.group_number)
print(cloned_group.courses)

print(group is cloned_group)
print(group.courses is cloned_group.courses)


course = CourseTemplate(
    "Python Basic",
    40,
    ["Variables", "Loops", "Functions"]
)

cloned_course = course.clone()

cloned_course.name = "Python Advanced"
cloned_course.duration = 60
cloned_course.topics.append("OOP")

print(course.name)
print(course.duration)
print(course.topics)

print(cloned_course.name)
print(cloned_course.duration)
print(cloned_course.topics)


python_course = CourseTemplate(
    "Python Basic", 40, ["Variables", "Loops", "Functions"]
)

sql_course = CourseTemplate(
    "SQL Basic", 20, ["SELECT", "JOIN", "INSERT"]
)

study_plan = StudyPlan(
    "Python Developer", [python_course, sql_course], 12
)

cloned_plan = study_plan.clone()

cloned_plan.name = "Advanced Python Developer"
cloned_plan.courses[0].topics.append("OOP")

print(study_plan.courses[0].topics)
print(cloned_plan.courses[0].topics)