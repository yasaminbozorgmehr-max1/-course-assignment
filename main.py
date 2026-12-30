from course import Course


def main():
    # Part (f): Create two different Course objects.
    course1 = Course("Python Programming", "Dr. Ahmadi", 3)
    course2 = Course("Discrete Mathematics", "Dr. Rezaei", 30)

    # Enroll several students in each course.
    course1.enroll("Ali Mohammadi")
    course1.enroll("Sara Karimi")
    course1.enroll("Ali Mohammadi")  # Duplicate student.
    course1.enroll("Maryam Hosseini")
    course1.enroll("Reza Sadeghi")  # Course is full.

    course2.enroll("Hossein Najafi")
    course2.enroll("Neda Azizi")

    # Print information about both courses.
    print("\n--- Course Information ---")
    print(course1)
    print(course2)

    print("\n--- Course Status ---")
    print(course1.get_status())
    print(course2.get_status())

    # Compare the courses using the < operator.
    print("\n--- Comparison Result ---")
    if course1 < course2:
        print(f"{course2.title} has more students than {course1.title}.")
    elif course2 < course1:
        print(f"{course1.title} has more students than {course2.title}.")
    else:
        print("Both courses have the same number of students.")


if __name__ == "__main__":
    main()
