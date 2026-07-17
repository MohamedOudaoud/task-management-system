# TaskFlow — Project Overview

## 1. Project Vision

> TaskFlow is a web-based task management system that allows users to register, organize, prioritize, and monitor their daily tasks through a responsive interface built with Flask and Tailwind CSS.

## 2. Technology Stack

**Frontend**
- HTML5
- Tailwind CSS
- Vanilla JavaScript

**Backend**
- Python
- Flask

**Database**
- SQLite

**Tools**
- Git & GitHub
- VS Code
- Postman (optional, for API testing)

## 3. Actor

There is a single actor in this system:

- **User** — a person who registers, logs in, and manages their own tasks.

## 4. Functional Requirements

### Authentication
- Register
- Login
- Logout

### Task Management
- Create task
- Edit task
- Delete task
- View tasks

### Dashboard
- Statistics (task counts by status/priority)
- Recent tasks

### Search
- Search tasks by title

### Filter
- Filter by status
- Filter by category
- Filter by priority

### Profile
- Update username
- Update password (optional)

## 5. Non-Functional Requirements

- Responsive user interface (works on desktop and mobile)
- Easy and intuitive to use
- Secure password storage (hashed, never stored in plaintext)
- Fast page loads
- Data persistence across sessions
- Clean, maintainable, and well-organized code
- Clear separation of concerns between routes, models, and business logic

## 6. Use Cases

The user can:

1. Register
2. Login
3. Logout
4. Create task
5. Edit task
6. Delete task
7. View tasks
8. Search tasks
9. Filter tasks
10. View dashboard

## 7. Project Folder Structure

```
TaskFlow/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   └── taskflow.db
│
├── templates/
│
├── static/
│   ├── js/
│   └── images/
│
├── routes/
│
├── models/
│
├── utils/
│
└── docs/
```

## 8. Data Model Summary

Two entities, one relationship:

- **User** (`id`, `username`, `email`, `password_hash`)
- **Task** (`id`, `title`, `description`, `priority`, `status`, `category`, `due_date`, `created_at`, `user_id`)

Relationship: one `User` owns many `Task`s (1 — *).

See `05_ER_Diagram` for the full entity-relationship diagram.