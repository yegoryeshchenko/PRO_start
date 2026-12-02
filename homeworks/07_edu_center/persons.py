from functools import total_ordering

from validators import (AgeValidator, AverageGradeValidator, EmailValidator, HourlyRateValidator)

class Person:
    age = AgeValidator()
    email = EmailValidator()

    def __init__(self, first_name, last_name, age, email):
        if not isinstance(first_name, str):
            raise TypeError("first_name must be a string")
        if len(first_name.strip()) == 0:
            raise ValueError("first_name cannot be empty")
        self.first_name = first_name.strip()
        if not isinstance(last_name, str):
            raise TypeError("last_name must be a string")
        if len(last_name.strip()) == 0:
            raise ValueError("last_name cannot be empty")
        self.last_name = last_name.strip()

        self.age = age
        self.email = email

    def __str__(self):
        return f"{self.first_name} {self.last_name}, age: {self.age}, email: {self.email}"


@total_ordering
class Student(Person):
    average_grade = AverageGradeValidator()

    def __init__(self, first_name, last_name, age, email, group_number, courses, average_grade):
        super().__init__(first_name, last_name, age, email)
        self.group_number = group_number
        self.courses = courses
        self.average_grade = average_grade

    def __str__(self):
        return f"{super().__str__()}, group: {self.group_number}, courses: {', '.join(self.courses)}, average grade: {self.average_grade}"

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade == other.average_grade

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade < other.average_grade


@total_ordering
class Teacher(Person):
    hourly_rate = HourlyRateValidator()

    def __init__(self, first_name, last_name, age, email, specialization, experience, hourly_rate):
        super().__init__(first_name, last_name, age, email)
        self.specialization = specialization
        self.experience = experience
        self.hourly_rate = hourly_rate

    def __str__(self):
        return f"{super().__str__()}, specialization: {self.specialization}, experience: {self.experience}, hourly rate: {self.hourly_rate}"

    def __eq__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience == other.experience

    def __lt__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience < other.experience


class Administrator(Person):
    def __init__(self, first_name, last_name, age, email, position, access_level):
        super().__init__(first_name, last_name, age, email)
        self.position = position
        self.access_level = access_level

    def __str__(self):
        return f"{super().__str__()}, position: {self.position}, access_level: {self.access_level}"
