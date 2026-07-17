# TaskFlow — Functional Requirements

Each requirement is identified with an ID in the format `FR-XX`, used for traceability with use cases, test cases, and the internship report.

## 1. Authentication

| ID | Requirement | Description | Priority |
|---|---|---|---|
| FR-01 | Register | A visitor can create an account by providing a username, email, and password. The password is hashed before storage. | High |
| FR-02 | Login | A registered user can log in with email and password. On success, a session is created. | High |
| FR-03 | Logout | A logged-in user can end their session and return to the login page. | High |

**Business rules**
- Email must be unique across users.
- Password must meet a minimum length (e.g. 8 characters).
- A user cannot access task-related pages without an active session.

## 2. Task Management

| ID | Requirement | Description | Priority |
|---|---|---|---|
| FR-04 | Create task | A logged-in user can create a task with a title, description, priority, category, and due date. | High |
| FR-05 | Edit task | A user can modify any field of a task they own. | High |
| FR-06 | Delete task | A user can permanently delete a task they own. | High |
| FR-07 | View tasks | A user can see a list of all their own tasks. | High |

**Business rules**
- A task always belongs to exactly one user (`user_id`).
- A user can only view, edit, or delete their own tasks — never another user's.
- Title is mandatory; other fields may be optional depending on implementation.

## 3. Dashboard

| ID | Requirement | Description | Priority |
|---|---|---|---|
| FR-08 | View statistics | The dashboard shows counts of tasks by status (e.g. pending, in progress, done). | Medium |
| FR-09 | View recent tasks | The dashboard shows the most recently created or updated tasks. | Medium |

## 4. Search

| ID | Requirement | Description | Priority |
|---|---|---|---|
| FR-10 | Search by title | A user can search their tasks by typing a keyword matched against the task title. | Medium |

## 5. Filter

| ID | Requirement | Description | Priority |
|---|---|---|---|
| FR-11 | Filter by status | A user can filter the task list by status. | Medium |
| FR-12 | Filter by category | A user can filter the task list by category. | Medium |
| FR-13 | Filter by priority | A user can filter the task list by priority level. | Medium |

## 6. Profile

| ID | Requirement | Description | Priority |
|---|---|---|---|
| FR-14 | Update username | A user can change their displayed username. | Low |
| FR-15 | Update password | A user can change their password, optionally requiring the current password for confirmation. | Low |

## Summary Table

| Category | Requirement Count | IDs |
|---|---|---|
| Authentication | 3 | FR-01 – FR-03 |
| Task Management | 4 | FR-04 – FR-07 |
| Dashboard | 2 | FR-08 – FR-09 |
| Search | 1 | FR-10 |
| Filter | 3 | FR-11 – FR-13 |
| Profile | 2 | FR-14 – FR-15 |
| **Total** | **15** | |

## Non-Functional Requirements (reference)

Covered in detail in `01_Project_Overview.md`. Summary:

- Responsive UI
- Secure password storage (hashing)
- Fast page loads
- Data persistence
- Clean, maintainable code
- Clear separation of concerns (routes / models / utils)