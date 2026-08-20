# Internship Application Tracker
A Django-based web application for managing and tracking internship applications from a single dashboard.

## Features

- User registration and login
- Add internship applications
- Edit application details
- Delete applications
- View detailed application information
- Search applications by company name or role
- Filter applications by status
- Filter applications by priority
- Combine search, status, and priority filters
- Dashboard with application statistics
- Application status distribution using Chart.js
- Interview, offer, and acceptance rate calculations
- Recent applications section
- Upcoming interview tracking
- Upcoming deadline tracking
- High-priority application tracking
- Human-readable deadline and interview timing
- Quick status-based navigation from the dashboard
- Responsive Bootstrap interface

## Tech Stack

- Python
- Django
- HTML
- Bootstrap
- JavaScript
- Chart.js
- SQLite
- Git & GitHub

## Project Structure
```text
internship-application-tracker/
│
├── internship_tracker/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── tracker/
│   ├── migrations/
│   ├── templates/
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── templates/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/kartikeykushwah97/internship-application-tracker

cd internship-application-tracker
```
### 2. Create a virtual environment
```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```
### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key
DEBUG=True
```

## Database Setup

```bash
python manage.py migrate
```
## Running the Project

```bash
python manage.py runserver

```
Open the local development server in your browser.

```text
http://127.0.0.1:8000/

```

## Dashboard

The dashboard provides an overview of internship applications, including application counts, status distribution, rates, deadlines, interviews, and priority applications.

## Screenshots

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard.png)

### Dashboard — Upcoming Applications

![Dashboard Upcoming](screenshots/dashboard_2.png)

### Application List

![Application List](screenshots/application_list.png)

### Application Details

![Application Details](screenshots/application_detail.png)

### Add Application

![Add Application](screenshots/add_application.png)


## Future Improvements

- Deployment to a production environment
- PostgreSQL database support
- Email or notification reminders
- Advanced analytics
- Resume version management improvements
- Application activity history

## Author

Kartikey Kushwah