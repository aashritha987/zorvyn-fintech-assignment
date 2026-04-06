# Finance Data Processing and Access Control Backend

A professional Django REST backend built for a finance dashboard system with role-based access control, financial record management, and summary analytics.

This project was designed to emphasize:

- clean backend architecture
- clear separation of concerns
- strong validation and access control
- evaluator-friendly documentation
- practical, production-style backend thinking

## Overview

The system supports:

- user creation and management
- role-based access control with `ADMIN`, `ANALYST`, and `VIEWER`
- financial record CRUD operations
- filtering, pagination, and search
- dashboard summary analytics
- JWT-based authentication
- Swagger/OpenAPI documentation
- automated tests

## Tech Stack

- Django 5
- Django REST Framework
- PostgreSQL
- Simple JWT
- drf-spectacular
- django-filter

## Architecture

The project follows a modular Django architecture with app-level separation and a lightweight service/query layer.

### Apps

- `apps/authentication`: JWT login and token refresh
- `apps/users`: custom user model, user management, role handling
- `apps/finance`: financial record CRUD, filtering, and soft delete
- `apps/dashboard`: summary analytics and trends
- `apps/common`: shared permissions, pagination, exception handling, and health check
- `config/settings`: environment-based settings for local, test, and production

### Internal Pattern

- `models.py`: domain entities and persistence
- `api/serializers.py`: request validation and response shaping
- `api/views.py`: transport/controller layer
- `services.py`: write/business operations
- `selectors.py`: read/query aggregation logic

This structure keeps business logic out of views and makes the codebase more maintainable and easier to reason about during evaluation.

## Role Model

- `ADMIN`: full access to users and financial records
- `ANALYST`: read access to records and dashboard summaries
- `VIEWER`: read-only access to records and dashboard summaries

## Features Implemented

- User and role management
- Active and inactive user status
- Financial records CRUD
- Record filtering by date, category, and type
- Search and ordering for records
- Dashboard summary APIs
- Total income, total expenses, net balance
- Category-wise totals
- Recent activity
- Monthly trends
- JWT authentication
- Role-based access control
- Input validation and useful error responses
- Soft delete for financial records
- Pagination
- Swagger/OpenAPI documentation
- Automated tests

## API Documentation

After starting the server:

- Health Check: `/api/health/`
- Swagger UI: `/api/docs/swagger/`
- ReDoc: `/api/docs/redoc/`
- OpenAPI Schema: `/api/schema/`

## Core Endpoints

### Authentication

- `POST /api/auth/login/`
- `POST /api/auth/refresh/`

### Users

- `GET /api/users/me/`
- `GET /api/users/`
- `POST /api/users/`
- `PATCH /api/users/{id}/`

### Financial Records

- `GET /api/records/`
- `POST /api/records/`
- `GET /api/records/{id}/`
- `PATCH /api/records/{id}/`
- `DELETE /api/records/{id}/`

### Dashboard

- `GET /api/dashboard/summary/`

## Example Query Usage

### Record filtering

```text
/api/records/?record_type=EXPENSE&category=Operations&start_date=2026-01-01&end_date=2026-03-31
```

### Dashboard summary by date range

```text
/api/dashboard/summary/?start_date=2026-01-01&end_date=2026-03-31
```

## Local Setup

### 1. Clone the project

```bash
git clone <your-repository-url>
cd zorvyn-fintech-assignment
```

### 2. Create and activate a virtual environment

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Git Bash:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and update the PostgreSQL credentials.

Example:

```env
DJANGO_SECRET_KEY=replace-with-a-long-random-secret
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
DJANGO_TIME_ZONE=Asia/Kolkata

POSTGRES_DB=finance_dashboard
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_actual_password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

### 5. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a superuser

```bash
python manage.py createsuperuser
```

### 7. Seed demo data

```bash
python manage.py seed_demo_data
```

Demo credentials:

- `admin@example.com / Admin@12345`
- `analyst@example.com / Analyst@12345`
- `viewer@example.com / Viewer@12345`

### 8. Run the development server

```bash
python manage.py runserver
```

## Running Tests

Tests use SQLite so they can run independently of PostgreSQL setup.

PowerShell:

```powershell
$env:DJANGO_SETTINGS_MODULE="config.settings.test"
.\.venv\Scripts\python manage.py test
```

Git Bash:

```bash
export DJANGO_SETTINGS_MODULE=config.settings.test
./.venv/Scripts/python.exe manage.py test
```

## Available Settings Modules

- Local development: `config.settings.local`
- Test configuration: `config.settings.test`
- Production baseline: `config.settings.production`

## Screenshots

The following screenshots demonstrate the implemented API flows, admin visibility, and test reliability.

### Swagger Overview

![Swagger Overview](docs/screenshots/swagger-overview.png)

### Login Success

![Login Success](docs/screenshots/auth-login-success.png)

### Current User Endpoint

![Current User Endpoint](docs/screenshots/users-endpoint.png)

### Records Listing

![Records Listing](docs/screenshots/records-list.png)

### Record Creation

![Record Creation](docs/screenshots/record-create.png)

### Dashboard Summary

![Dashboard Summary](docs/screenshots/dashboard-summary.png)

### Django Admin

![Django Admin](docs/screenshots/django-admin.png)

### Tests Passing

![Tests Passing](docs/screenshots/tests-passing.png)

## Validation and Reliability Notes

- authentication is required for protected endpoints
- role-based permissions are enforced at the API layer
- invalid financial data is rejected with `400` responses
- unauthorized access returns appropriate `401` or `403` responses
- soft delete is used instead of hard delete for financial records

## Assumptions and Trade-offs

- PostgreSQL was chosen as the primary database because the domain is relational and summary queries fit well with SQL aggregation.
- JWT was chosen for simplicity and clear API authentication flow.
- A modular service/query structure was used on top of Django to keep business logic cleaner than a view-heavy implementation.
- Soft delete was added as a practical enhancement for finance records.
- SQLite is used only for fast isolated test execution, while PostgreSQL remains the intended runtime database.

## Submission Notes

- this project is focused on backend correctness, structure, and maintainability rather than production-scale infrastructure
- the API is designed to be easy to inspect using Swagger
- demo data is included so the evaluator can test the system quickly
- automated tests are included to demonstrate reliability

## Future Improvements

- deploy the backend publicly and attach live Swagger URL
- add Docker support if needed
- add audit log history for user and record changes
- add rate limiting and refresh token blacklisting
- expand analytics with weekly summaries and richer category comparisons
