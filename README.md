
# Student Management System

A Python-based Student Management System connected to a PostgreSQL database.

## Project Overview

This project is being developed to manage student information through a Python application with PostgreSQL database integration.

## Technologies Used

- Python
- PostgreSQL
- Psycopg 3
- python-dotenv
- Git and GitHub

## Project Structure

```text
StudentManagementSystem/
├── .gitignore
├── database.py
├── main.py
├── manager.py
├── requirements.txt
├── student.py
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/USERNAME/StudentManagementSystem.git
cd StudentManagementSystem
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=student_management
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
```

Never upload your `.env` file.

### 5. Run the application

```bash
python main.py
```

## Project Status

Currently in development.

## Learning Objectives

- Python programming
- Object-oriented programming
- PostgreSQL integration
- Database operations
- Git and GitHub


## Features

- Add new student records
- View all student records
- Search students by ID
- Update student information
- Delete student records
- Calculate average marks
- Validate user input
- Store records in PostgreSQL

## Database

The application uses PostgreSQL to store student records.

The `students` table contains:

| Column | Type | Purpose |
|---|---|---|
| student_id | INTEGER | Primary key |
| name | VARCHAR(100) | Student name |
| age | INTEGER | Student age |
| course | VARCHAR(100) | Course name |
| marks | NUMERIC(5,2) | Student marks |
