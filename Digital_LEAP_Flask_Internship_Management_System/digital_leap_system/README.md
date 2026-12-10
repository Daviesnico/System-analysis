# Digital LEAP Internship Management System (Flask Edition)

## Technology stack
- Backend: Python Flask
- Database access: Flask-SQLAlchemy / SQLAlchemy
- Database: PostgreSQL (recommended); SQLite for local first-run demonstration
- Front end: HTML templates, CSS and Jinja
- IDE: PyCharm
- Database administration: pgAdmin

## Run in PyCharm on Windows
1. Extract the ZIP and open the `digital_leap_system` folder in PyCharm.
2. Select Python 3.11 or newer and create a project virtual environment.
3. Open the PyCharm Terminal and run:

   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Optional: copy `.env.example` to `.env`. Leave `DATABASE_URL` unset to use the local SQLite demo database, or set it to your PostgreSQL connection string.
5. Start the application:

   ```powershell
   python run.py
   ```
6. Open `http://127.0.0.1:5000` in a browser.
7. Demo login: `admin@digital-leap.local` / `Admin123!`.

The application creates its tables and the demo administrator on first start. Change the demo password before any shared use. The development server and default secret are for local demonstration only.

## Configure PostgreSQL with pgAdmin
1. Install PostgreSQL and pgAdmin.
2. In pgAdmin, create a database named `digital_leap`.
3. Copy `.env.example` to `.env` and set `DATABASE_URL`, for example:

   ```text
   DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/digital_leap
   SECRET_KEY=your-long-random-secret
   ```
4. Install dependencies with `pip install -r requirements.txt` and run `python run.py`. Flask-SQLAlchemy creates missing tables from the model definitions.
5. `sql/schema.sql` is also provided as a reference schema for manual review or database creation. Do not run it over an existing populated schema without first backing up the database.

## Implemented prototype functions
- Session-based sign-in and sign-out with password hashing.
- CSRF protection for form submissions.
- Dashboard counts for students, applications, open opportunities and active placements.
- Admin/coordinator access checks on student registration, organization creation and opportunity creation.
- Student registration and student listing.
- Host organization creation and listing.
- Internship opportunity creation and listing.
- Read-only listing pages for applications, placements, internship visits, reports and assessments.
- SQLAlchemy models for users, students, supervisors, coordinators, host organizations, opportunities, applications, placements, visits, reports, assessments, notifications and audit logs.
- Basic audit records for sign-in and selected create operations.

## Known limitations
This is an academic prototype, not a finished production platform. Application submission and approval, placement assignment, supervisor assignment, visit scheduling, report file upload, assessment entry, notification delivery, account administration, and comprehensive role-specific student/supervisor/host dashboards are not implemented as complete workflows. Several existing modules are currently read-only list pages. PostgreSQL deployment, migration from any older database, backup/recovery, and security hardening must be tested in the target environment.

## Security and deployment notes
- Replace the demo password and `SECRET_KEY` before deployment.
- Use HTTPS, secure cookie settings, least-privilege database credentials, backups and access logging.
- Add complete authorization checks for every data operation and validate uploads before enabling report attachments.
- Use a migration tool such as Flask-Migrate/Alembic when evolving a populated database; `create_all()` does not alter existing tables.
- Do not commit `.env`, passwords or production credentials.

## Screenshots
The `screenshots/` directory contains interface reference images from the earlier prototype. They are retained as design references and should not be treated as freshly captured evidence of the converted Flask application.
