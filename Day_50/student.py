
class Student:
    def __init__(self, name, course, marks):
        name = name.strip()
        course = course.strip()

        if not name:
            raise ValueError("Student name cannot be empty.")

        if not course:
            raise ValueError("Course cannot be empty.")

        if not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100.")

        self.name = name
        self.course = course
        self.marks = marks
