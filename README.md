# Django Learning Center LMS

A web-based University Management System built with **Python and Django**. This project helps manage students, teachers, and subjects through a simple and modern interface.

## Screenshots

### Main Page

![Main-page](screenshots/main-page.png)

### Student Detail

![Student-detail](screenshots/student-detail.png)

## Features

- **Student Management** — Add, view, update, and delete student records.
- **Teacher Management** — Manage teacher information.
- **Subject Management** — Create and manage academic subjects.
- **Student Profiles** — View detailed student information and profile photos.
- **PDF Generation** — Generate and download student information as PDF documents.
- **QR Code Generation** — Generate QR codes linking directly to student profiles.
- **Subject Filtering** — Filter students by their assigned subjects.
- **Responsive UI** — Modern interface built with Bootstrap.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- Bootstrap 5
- PostgreSQL / SQLite
- ReportLab
- qrcode

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AkbarkhonFayzullayev/Django-Learning-Center-LMS.git
cd Django-Learning-Center-LMS
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## Project Structure

```text
Django-University-LMS/
│
├── apps/
│   ├── core/
│   ├── students/
│   ├── teachers/
│   └── academics/
│
├── config/
│
├── templates/
├── static/
├── media/
├── manage.py
├── requirements.txt
└── README.md
```

## Purpose

This project was developed as a portfolio project to practice Django development, database relationships, CRUD operations, PDF generation, QR code integration, and responsive frontend design.

## Author

**Your Name**

GitHub: [@AkbarkhonFayzullayev](https://github.com/AkbarkhonFayzullayev)
