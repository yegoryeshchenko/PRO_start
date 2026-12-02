from copy import deepcopy

class Prototype:
    def clone(self):
        return deepcopy(self)


class TrainingGroup(Prototype):

    def __init__(self, group_number, students, courses):
        self.group_number = group_number
        self.students = students
        self.courses = courses

class CourseTemplate(Prototype):
    def __init__(self, name, duration, topics):
        self.name = name
        self.duration = duration
        self.topics = topics


class StudyPlan(Prototype):
    def __init__(self, name, courses, duration):
        self.name = name
        self.courses = courses
        self.duration = duration