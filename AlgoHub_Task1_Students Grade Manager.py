"""
Week 2 Mini Project: Student Grade Manager

"""

# PERSON (Base Class)

class Person:
    """A simple base class representing a person with a name and age."""

    def __init__(self, name, age):
        # Protected attributes (encapsulation) - accessed via methods, not directly
        self._name = name
        self._age = age

    def get_name(self):
        """Return the person's name."""
        return self._name

    def get_age(self):
        """Return the person's age."""
        return self._age

    def display_info(self):
        """Return a formatted string describing the person.
        Subclasses can override/extend this using super()."""

        return f"Name: {self._name} | Age: {self._age}"

    def __str__(self):
        return self.display_info()


# STUDENT (Inherits from Person)

class Student(Person):
    """Represents a student who extends Person with an ID and a set of grades."""

    def __init__(self, name, age, student_id):
        # Reuse the parent constructor instead of repeating name/age setup
      
        super().__init__(name, age)
        self._student_id = student_id
        self._grades = {}  # subject -> grade (0-100)

    def get_student_id(self):
        return self._student_id

    def add_grade(self, subject, grade):
        """Add or update a grade for a subject. Validates the grade range."""
       
        if not isinstance(grade, (int, float)):
            raise TypeError("Grade must be a number.")
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100.")

        self._grades[subject] = grade

    def get_grades(self):
        """Return a copy of the grades dictionary (protects internal state)."""
      
        return dict(self._grades)

    def calculate_average(self):
        """Return the average grade, or 0 if no grades exist yet."""
      
        if not self._grades:
            return 0
        return sum(self._grades.values()) / len(self._grades)

    def get_letter_grade(self):
        """Convert the numeric average into a letter grade."""
      
        average = self.calculate_average()

        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def display_info(self):
        """Override the parent method to include student-specific details."""
      
        base_info = super().display_info()  # reuse the parent's formatting
        average = self.calculate_average()
        letter = self.get_letter_grade()
        return (
            f"{base_info} | Student ID: {self._student_id} | "
            f"Average: {average:.2f} | Grade: {letter}"
        )


# GRADE MANAGER (Manages Student objects)

class GradeManager:
    """Manages student records: adding students, recording grades, and reporting."""

    def __init__(self):
        self._students = {}  # student_id -> Student object

    def add_student(self, name, age, student_id):
        """Create and register a new Student. Prevents duplicate IDs."""
      
        if student_id in self._students:
            raise ValueError(f"Student ID '{student_id}' already exists.")

        student = Student(name, age, student_id)
        self._students[student_id] = student
        return student

    def remove_student(self, student_id):
        """Remove a student by ID. Returns True if removed, False if not found."""
       
        if student_id in self._students:
            del self._students[student_id]
            return True
        return False

    def get_student(self, student_id):
        """Return a Student object by ID, or None if not found."""
       
        return self._students.get(student_id)

    def record_grade(self, student_id, subject, grade):
        """Add a grade to a specific student's record."""
      
        student = self.get_student(student_id)
        if student is None:
            raise KeyError(f"No student found with ID '{student_id}'.")
        student.add_grade(subject, grade)

    def list_students(self):
        """Return all Student objects as a list."""
      
        return list(self._students.values())

    def class_average(self):
        """Return the average of all students' averages (the overall class average)."""
      
        students = self.list_students()
        if not students:
            return 0
        total = sum(student.calculate_average() for student in students)
        return total / len(students)

    def top_student(self):
        """Return the Student object with the highest average grade, or None."""
      
        students = self.list_students()
        if not students:
            return None
        return max(students, key=lambda s: s.calculate_average())

    def display_all_students(self):
        """Print a formatted report of every registered student."""
      
        students = self.list_students()
        if not students:
            print("No students registered yet.")
            return

        print("\n" + "-" * 60)
        print("STUDENT REPORT")
        print("-" * 60)
        for student in students:
            print(student.display_info())
        print("-" * 60)

# CLI APPLICATION

def print_menu():
    print("\n" + "=" * 45)
    print("       STUDENT GRADE MANAGER")
    print("=" * 45)
    print("1. Add Student")
    print("2. Record Grade")
    print("3. View Student Report")
    print("4. View All Students")
    print("5. Class Average & Top Student")
    print("6. Remove Student")
    print("7. Exit")
    print("=" * 45)


def get_float_input(prompt):
    """Keep asking until the user enters a valid number."""
   
    while True:
        raw_value = input(prompt).strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Please enter a valid number.\n")


def add_student(manager):
    name = input("Enter student name: ").strip()
    age = get_float_input("Enter student age: ")
    student_id = input("Enter a unique student ID: ").strip()

    try:
        manager.add_student(name, int(age), student_id)
        print(f"\n Student '{name}' added with ID '{student_id}'.")
    except ValueError as error:
        print(f"\n Error: {error}")


def record_grade(manager):
    student_id = input("Enter student ID: ").strip()
    subject = input("Enter subject name: ").strip()
    grade = get_float_input("Enter grade (0-100): ")

    try:
        manager.record_grade(student_id, subject, grade)
        print(f"\n Grade recorded for {subject}.")
    except (KeyError, ValueError, TypeError) as error:
        print(f"\n Error: {error}")


def view_student_report(manager):
    student_id = input("Enter student ID: ").strip()
    student = manager.get_student(student_id)

    if student is None:
        print("\n No student found with that ID.")
        return

    print("\n" + student.display_info())
    grades = student.get_grades()
    if grades:
        print("Subject breakdown:")
        for subject, grade in grades.items():
            print(f"  - {subject}: {grade}")
    else:
        print("No grades recorded yet.")


def view_all_students(manager):
    manager.display_all_students()


def view_class_stats(manager):
    average = manager.class_average()
    top = manager.top_student()

    print(f"\nClass Average: {average:.2f}")
    if top:
        print(f"Top Student: {top.get_name()} ({top.calculate_average():.2f} average)")
    else:
        print("No students registered yet.")


def remove_student(manager):
    student_id = input("Enter student ID to remove: ").strip()
    if manager.remove_student(student_id):
        print("\n Student removed.")
    else:
        print("\n No student found with that ID.")


def main():
    manager = GradeManager()

    while True:
        print_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_student(manager)
        elif choice == "2":
            record_grade(manager)
        elif choice == "3":
            view_student_report(manager)
        elif choice == "4":
            view_all_students(manager)
        elif choice == "5":
            view_class_stats(manager)
        elif choice == "6":
            remove_student(manager)
        elif choice == "7":
            print("\nGoodbye!")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 7.")


if __name__ == "__main__":
    main()