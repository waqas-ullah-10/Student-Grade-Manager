# Student-Grade-Manager

A command-line application built with core Python that lets you add students, record their grades, and generate reports — built using classes, inheritance, and encapsulation.

This project was built as part of my Week 2 "Functions, OOP & Modules" learning track during my Python internship at AlgoHub, focused on translating Object-Oriented Programming concepts into a working, real-world CLI tool.

# Features

# Student Management
- Add new students with a name, age, and unique student ID
- Prevents duplicate student IDs
- Remove students from the system

# Grade Tracking
- Record grades for a student across multiple subjects
- Automatically calculates the average and converts it into a letter grade (A–F)
- View a full report for a single student, including a subject-by-subject breakdown

# Class Insights
- View a report for every registered student at once
- Calculate the overall class average
- Identify the top-performing student

All features run through a single, menu-driven CLI, so the user can manage the entire class without restarting the program.

# Project Design

The project is structured around three classes:

- **`Person`** — a base class that holds shared attributes like name and age
- **`Student`** — inherits from `Person` and extends it with a student ID and grade tracking (average, letter grade)
- **`GradeManager`** — manages a collection of `Student` objects and handles adding, removing, and reporting on them

The `Student` class overrides `display_info()` from `Person` while still reusing the parent's logic through `super()` — a simple, practical example of inheritance and polymorphism.

## Example

```
=============================================
       STUDENT GRADE MANAGER
=============================================
1. Add Student
2. Record Grade
3. View Student Report
4. View All Students
5. Class Average & Top Student
6. Remove Student
7. Exit
=============================================
Choose an option (1-7): 1
Enter student name: Ali Khan
Enter student age: 20
Enter a unique student ID: S001

Student 'Ali Khan' added with ID 'S001'.
```

## Future Improvements
- Persist student data to a file (JSON or CSV) so it isn't lost on exit
- Support multiple grade entries per subject with automatic averaging
- Add sorting and filtering options when viewing all students
- Add unit tests for the core classes

## License
This project is open source and available for personal or educational use.
