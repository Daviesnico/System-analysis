# Flask Backend Conversion and Setup Notes

## Conversion summary
The original FastAPI entry point has been replaced with a Flask application factory (`app.create_app`). URL handlers are registered in `app/routes.py`; persistent entities are defined in `app/models.py` using Flask-SQLAlchemy; password utilities are in `app/security.py`; and HTML is rendered from `app/templates` with shared styles in `app/static/style.css`.

## Request flow
1. Browser sends an HTTP request to the Flask development server.
2. The registered route validates the request and checks the signed-in session.
3. The route reads or writes records through Flask-SQLAlchemy.
4. Jinja templates render HTML and the browser displays the result.
5. Form posts include a CSRF token supplied by Flask-WTF.

## Main routes
| Route | Purpose |
|---|---|
| `/login` | Sign in |
| `/logout` | Sign out |
| `/` | Dashboard metrics |
| `/students` | Student list |
| `/students/new` | Register a student |
| `/organizations` | Host organization list |
| `/organizations/new` | Add an organization |
| `/opportunities` | Internship opportunity list |
| `/opportunities/new` | Create an opportunity |
| `/applications` | Read-only application list |
| `/placements` | Read-only placement list |
| `/visits` | Read-only visit list |
| `/reports` | Read-only report list |
| `/assessments` | Read-only assessment list |
| `/health` | Health check |

## Local verification checklist
- [ ] Install dependencies in the PyCharm virtual environment.
- [ ] Start with `python run.py` and confirm the server starts on port 5000.
- [ ] Open `/health` and confirm `{"status":"ok"}`.
- [ ] Sign in using the local demo account.
- [ ] Confirm dashboard metrics load.
- [ ] Register a student and confirm it appears in the student list.
- [ ] Add an organization and confirm it appears in the organization list.
- [ ] Create an opportunity and confirm it appears in the opportunity list.
- [ ] Sign out and confirm protected pages redirect to sign-in.
- [ ] Configure PostgreSQL separately and repeat the checks against the PostgreSQL database.

## Scope and test status
The source code has been converted to Flask and receives a static/import/runtime smoke check before packaging. A full end-to-end browser test and a live PostgreSQL integration test require a configured target environment and should be completed by the project team. The workflows listed as limitations in the README are not represented as completed features.
