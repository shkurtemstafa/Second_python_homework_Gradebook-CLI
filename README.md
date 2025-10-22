# Gradebook CLI

A simple command-line application for managing student grades.

## Setup

1. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

2. Create sample data:
```bash
python scripts\seed.py
```

## Usage

### Add Students
```bash
python main.py add-student --name "John Doe"
```

### Add Courses
```bash
python main.py add-course --code CS101 --title "Intro to CS"
```

### Enroll Students
```bash
python main.py enroll --student-id 1 --course CS101
```

### Add Grades
```bash
python main.py add-grade --student-id 1 --course CS101 --grade 95
```

### List Data
```bash
python main.py list students --sort name
python main.py list courses --sort code
python main.py list enrollments --sort student_name
```

### Calculate Averages
```bash
python main.py avg --student-id 1 --course CS101
python main.py gpa --student-id 1
```

### Run Tests
```bash
python run_tests.py
```

## Design Decisions

- JSON storage for simplicity
- Class-based models for data structure
- Service layer for business logic
- CLI with argparse for user interface
- Basic logging for debugging

## Limitations

- Single file storage (no concurrent access)
- No database features
- Basic validation only
- No user authentication
