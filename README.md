# Team Task Manager Web App

A full-stack task management application with role-based access control, designed for teams to manage projects and track tasks efficiently.

## Project Overview
This application allows an Admin to create projects and assign tasks to Members. Members can view their assigned tasks and update their status. The project features a premium, dynamic UI with dark mode, glassmorphism, and responsive design, powered by a robust Django backend.

## Features
- **User Authentication:** Secure signup and login functionality.
- **Role-Based Access Control (RBAC):**
  - **Admin:** Can create projects and assign tasks.
  - **Member:** Can view assigned tasks and update task status.
- **Projects Management:** Admins can easily manage multiple team projects.
- **Task Management:** Real-time task tracking (Pending, In Progress, Completed).
- **Interactive Dashboard:** Aggregated metrics showing Total, Completed, Pending, and Overdue tasks.
- **Premium UI:** Glassmorphism, smooth animations, and a vibrant dark theme.

## Tech Stack
- **Backend:** Django, Django REST Framework (DRF)
- **Frontend:** HTML, CSS (Vanilla with modern aesthetics), Vanilla JavaScript
- **Database:** SQLite (default for simplicity, easily portable to PostgreSQL)
- **Deployment:** Ready for Railway (via Gunicorn and WhiteNoise)

## API Endpoints

### Authentication
- `POST /api/signup/` - Register a new user.
- `POST /api/login/` - Authenticate and get a token.

### Projects
- `GET /api/projects/` - Retrieve all projects.
- `POST /api/projects/` - Create a new project (Admin only).

### Tasks
- `GET /api/tasks/` - Retrieve tasks (all for Admin, assigned for Member).
- `POST /api/tasks/` - Create a new task (Admin only).
- `PUT /PATCH /api/tasks/{id}/` - Update a task (Members can update status).

### Dashboard & Users
- `GET /api/dashboard/` - Retrieve task statistics.
- `GET /api/users/` - Retrieve list of users (Admin only, for assignment).

## Setup Steps (Local Development)

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd task_manager
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Database Migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (Optional but recommended):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server:**
   ```bash
   python manage.py runserver
   ```
   The application will be available at `http://localhost:8000/`.

## Deployment to Railway
1. Push this repository to GitHub.
2. Go to [Railway.app](https://railway.app/), create a new project, and deploy from the GitHub repo.
3. Railway will automatically detect the Python environment and run the `Procfile` command: `python manage.py migrate && gunicorn task_manager.wsgi`.
