import pytest

from persons import Person, Student, Teacher
from prototype import TrainingGroup


@pytest.mark.parametrize("age, email, error, message", [
    (-5, "ivan@gmail.com", ValueError, "age must be >= 0"),
    ("20", "ivan@gmail.com", TypeError, "age must be an integer"),
    (30, "ivan.gmail.com", ValueError, "email must contain @"),
])
def test_person_invalid_age_or_email(age, email, error, message):
    with pytest.raises(error, match=message):
        Person("Ivan", "Petrenko", age, email)


@pytest.mark.parametrize("grade_a, grade_b, a_is_less", [
    (70, 90, True),
    (90, 70, False),
])
def test_student_comparison(grade_a, grade_b, a_is_less):
    a = Student("A", "A", 20, "a@gmail.com", 101, ["Python"], grade_a)
    b = Student("B", "B", 21, "b@gmail.com", 101, ["Python"], grade_b)
    assert (a < b) is a_is_less


def test_student_invalid_average_grade():
    with pytest.raises(ValueError, match="average grade must be between 0 and 100"):
        Student("A", "A", 20, "a@gmail.com", 101, ["Python"], 150)


def test_teacher_invalid_hourly_rate():
    with pytest.raises(ValueError, match="rate value must be > 0"):
        Teacher("A", "A", 30, "a@gmail.com", "SQL", 2, -10)


def test_person_str():
    person = Person("Ivan", "Petrenko", 30, "ivan@gmail.com")
    assert str(person) == "Ivan Petrenko, age: 30, email: ivan@gmail.com"


def test_teacher_compare_by_experience():
    junior = Teacher("A", "A", 30, "a@gmail.com", "SQL", 2, 20)
    senior = Teacher("B", "B", 40, "b@gmail.com", "Python", 10, 40)
    assert junior < senior


def test_group_clone_is_independent():
    group = TrainingGroup(101, [], ["Python"])
    clone = group.clone()
    clone.courses.append("Docker")
    assert group.courses == ["Python"]


test_student_comparison(70, 90, True)
test_student_comparison(90, 70, False)
test_person_str()
test_teacher_compare_by_experience()
