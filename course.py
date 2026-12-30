"""Course class for managing educational courses."""


class Course:
    """Represent an educational course.

    Attributes:
        title: Course title.
        instructor: Instructor name.
        capacity: Maximum number of students.
        students: List of enrolled student names (initially empty).
    """

    def __init__(self, title, instructor, capacity):
        self.title = title
        self.instructor = instructor
        self.capacity = capacity
        self.students = []

    def enroll(self, student_name):
        """Enroll a student if there is capacity and the name is new."""
        if student_name in self.students:
            print(f"{student_name} is already enrolled in {self.title}.")
            return False
        if len(self.students) >= self.capacity:
            print(f"Course {self.title} is full. {student_name} cannot enroll.")
            return False
        self.students.append(student_name)
        print(f"{student_name} enrolled in {self.title} successfully.")
        return True

    def get_status(self):
        """Return course status as a dictionary."""
        enrolled = len(self.students)
        remaining_capacity = self.capacity - enrolled
        filled_percent = (enrolled / self.capacity * 100) if self.capacity else 0.0
        return {
            "title": self.title,
            "instructor": self.instructor,
            "capacity": self.capacity,
            "enrolled": enrolled,
            "remaining_capacity": remaining_capacity,
            "filled_percent": round(filled_percent, 2),
            "students": list(self.students),
        }

    def __str__(self):
        """Return a readable string when the course is printed."""
        return (
            f"Course Title: {self.title}, "
            f"Instructor: {self.instructor}, "
            f"Enrolled Students: {len(self.students)}"
        )

    def __gt__(self, other):
        """Compare courses by number of enrolled students."""
        if not isinstance(other, Course):
            return NotImplemented
        return len(self.students) > len(other.students)

    def __lt__(self, other):
        """Compare courses by number of enrolled students."""
        if not isinstance(other, Course):
            return NotImplemented
        return len(self.students) < len(other.students)
