# ========================
# Student Management Script
# ========================

# Part 1: Class Definition
class Student:
    def __init__(self, name, email, grades=None):
        """Initialize a new Student."""
        self.name = name
        self.email = email
        self.grades = grades if grades else []

    def add_grade(self, grade):
        """Add a new grade to the student."""
        self.grades.append(grade)

    def average_grade(self):
        """Return average grade, 0 if no grades."""
        return sum(self.grades) / len(self.grades) if self.grades else 0

    def display_info(self):
        """Print student info and average grade."""
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average Grade: {self.average_grade():.2f}")
        print("-" * 40)

    def grades_tuple(self):
        """Return grades as an immutable tuple."""
        return tuple(self.grades)


# Part 2: Create Students & Add Grades
student1 = Student("Alice Johnson", "alice@example.com", [85, 92])
student2 = Student("Bob Smith", "bob@example.com", [78, 88])
student3 = Student("Carol Lee", "carol@example.com", [90, 95])

# Add 2 new grades to each
new_grades_list = [[88, 91], [82, 79], [87, 93]]
for student, new_grades in zip([student1, student2, student3], new_grades_list):
    for grade in new_grades:
        student.add_grade(grade)

# Display info for each student
for student in [student1, student2, student3]:
    student.display_info()


# Part 3: Dictionary & Set Integration
student_dict = {s.email: s for s in [student1, student2, student3]}

def get_student_by_email(email):
    """Safely retrieve a student by email."""
    student = student_dict.get(email)
    if student:
        return student
    print(f"No student found with email: {email}")
    return None

# Set of all unique grades
unique_grades = {grade for s in student_dict.values() for grade in s.grades}
print(f"Unique Grades Across All Students: {unique_grades}")
print("-" * 40)


# Part 4: Tuple Practice
grades_tuple = student1.grades_tuple()
print(f"{student1.name}'s Grades as Tuple: {grades_tuple}")
try:
    grades_tuple[0] = 100
except TypeError as e:
    print(f"Cannot modify tuple: {e}")
print("-" * 40)


# Part 5: List Operations
for student in [student1, student2, student3]:
    if student.grades:
        removed = student.grades.pop() # Remove last grade
        print(f"Removed last grade {removed} from {student.name}.")
    if student.grades:
        print(f"{student.name}'s first grade: {student.grades[0]}, last grade: {student.grades[-1]}")
    print(f"{student.name} now has {len(student.grades)} grades.\n")