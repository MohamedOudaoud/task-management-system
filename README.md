# TaskFlow

TaskFlow is a lightweight task management web application built with Python and Flask. It allows users to register, log in, create tasks, organize them by priority and category, track deadlines, and manage daily productivity from a clean dashboard.

This project was developed as an internship project and demonstrates a full-stack workflow using Flask, SQLite, HTML, Tailwind CSS, and JavaScript.

## Project Overview

TaskFlow helps users stay organized by providing a simple but effective workflow:

- Create an account and sign in securely
- Add tasks with title, description, category, priority, and due date
- View all personal tasks in one dashboard
- Search and filter tasks quickly
- Mark tasks as completed or reopen them when needed
- Delete tasks when they are no longer needed

## Features

- User registration and login system
- Password hashing for secure storage
- Personalized dashboard for each user
- Task creation, update, and deletion
- Task filtering by priority and search term
- Task status tracking with completed/pending states
- Due date support
- Responsive UI for desktop and smaller screens
- SQLite database persistence

## Tech Stack

- Python 3
- Flask
- SQLite
- HTML5
- Tailwind CSS
- JavaScript

## Project Structure

```text
TaskFlow/
├── app.py
├── init_db.py
├── requirements.txt
├── README.md
├── database/
│   └── taskflow.db
├── Docs/
│   ├── 01_Project_Overview.md
│   ├── 02_Functional_Requirements.md
│   └── ...
├── models/
│   ├── task_model.py
│   └── user_model.py
├── routes/
│   ├── auth.py
│   └── tasks.py
├── static/
│   ├── images/
│   └── js/
│       ├── auth.js
│       └── tasks.js
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── index.html
│   ├── login.html
│   └── register.html
└── utils/
    ├── db_utils.py
    └── security.py
```

## Prerequisites

Before running this project, make sure you have:

- Python 3.10 or later
- pip installed
- A terminal or command prompt

## Installation

1. Clone the repository:

```bash
git clone https://github.com/MohamedOudaoud/task-management-system.git
cd task-management-system
```

2. Create a virtual environment (recommended):

```bash
python -m venv venv
```

3. Activate the virtual environment:

On Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Initialize the SQLite database:

```bash
python init_db.py
```

## Running the Application

Start the Flask app:

```bash
python app.py
```

Then open the app in your browser at:

```text
http://127.0.0.1:5000/
```

## Usage

### Register

- Go to the register page
- Enter your username, email, and password
- After successful registration, you will be redirected to the login page

### Login

- Sign in with your email and password
- Access the dashboard after authentication

### Manage Tasks

- Add a new task with a title, description, priority, category, and due date
- View all tasks in the dashboard
- Use the search bar and filters to quickly find tasks
- Mark tasks as done or reopen them
- Delete tasks you no longer need

## Database

This project uses SQLite with a local database file stored in:

```text
database/taskflow.db
```

The schema includes:

- users table
- tasks table
- foreign key relationship between tasks and users

## What Works Well

- Clear Flask project structure with separate routes, models, and utilities
- Solid authentication flow using session-based login
- Functional task CRUD operations
- Dashboard analytics and filtering logic
- Clean user-facing UI with modern styling

## Areas to Improve Later

This app is functional and works well, but there are still several enhancements worth doing later:

- Improve validation for password strength and email format
- Add CSRF protection
- Add task editing in a dedicated modal or form page
- Add pagination for large task lists
- Add unit tests for the models and routes
- Add user profile management and account settings
- Add dark mode and extra dashboard widgets
- Prepare the app for deployment on a production server

## Future Enhancements

Potential next steps for the project include:

- Drag-and-drop task organization
- Categories management page
- Notifications and reminders
- Dashboard charts for productivity analysis
- API support
- Deployment on Render, Railway, or Heroku

## GitHub Ready Summary

TaskFlow is a simple and practical Flask-based task management app designed to help users manage tasks effectively. It includes authentication, task tracking, dashboard analytics, and filtering features.