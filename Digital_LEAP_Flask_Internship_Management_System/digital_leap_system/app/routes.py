from datetime import date
from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, abort
from sqlalchemy import func
from . import db
from .models import User, Student, HostOrganization, InternshipOpportunity, Application, Placement, Visit, InternshipReport, Assessment, AuditLog
from .security import hash_password, verify_password

bp = Blueprint('main', __name__)

def current_user():
    uid = session.get('user_id')
    return db.session.get(User, uid) if uid else None

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not current_user():
            return redirect(url_for('main.login'))
        return view(*args, **kwargs)
    return wrapped

def admin_required(view):
    @wraps(view)
    @login_required
    def wrapped(*args, **kwargs):
        if current_user().role not in ('Admin', 'Coordinator'):
            abort(403)
        return view(*args, **kwargs)
    return wrapped

def audit(action, entity, entity_id=None):
    db.session.add(AuditLog(user_id=current_user().id if current_user() else None, action=action, entity_name=entity, entity_id=entity_id))

@bp.route('/health')
def health():
    return {'status': 'ok'}

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        user = User.query.filter_by(email=email).first()
        if user and user.is_active and verify_password(request.form.get('password', ''), user.password_hash):
            session.clear(); session['user_id'] = user.id
            audit('LOGIN', 'users', user.id); db.session.commit()
            return redirect(url_for('main.dashboard'))
        flash('Invalid email or password.', 'danger')
    return render_template('login.html')

@bp.route('/logout', methods=['POST'])
def logout():
    session.clear(); flash('You have signed out.', 'success')
    return redirect(url_for('main.login'))

@bp.route('/')
@login_required
def dashboard():
    metrics = [
        ('Students', Student.query.count()),
        ('Applications', Application.query.count()),
        ('Open opportunities', InternshipOpportunity.query.filter_by(status='Open').count()),
        ('Active placements', Placement.query.filter_by(status='Active').count()),
    ]
    return render_template('dashboard.html', metrics=metrics)

@bp.route('/students')
@admin_required
def students():
    return render_template('students.html', students=Student.query.order_by(Student.id.desc()).all())

@bp.route('/students/new', methods=['GET', 'POST'])
@admin_required
def student_new():
    if request.method == 'POST':
        f = request.form
        email, number, password = f.get('email','').strip().lower(), f.get('student_number','').strip(), f.get('password','')
        if len(password) < 8:
            flash('Password must contain at least 8 characters.', 'danger')
        elif User.query.filter_by(email=email).first() or Student.query.filter_by(student_number=number).first():
            flash('Email or student number already exists.', 'danger')
        else:
            user = User(full_name=f.get('full_name','').strip(), email=email, password_hash=hash_password(password), role='Student')
            db.session.add(user); db.session.flush()
            student = Student(user_id=user.id, student_number=number, programme=f.get('programme','').strip(), level=f.get('level','Year 3').strip(), phone=f.get('phone','').strip())
            db.session.add(student); db.session.flush(); audit('CREATE', 'students', student.id); db.session.commit()
            flash('Student registered successfully.', 'success'); return redirect(url_for('main.students'))
    return render_template('student_form.html')

@bp.route('/organizations')
@login_required
def organizations():
    return render_template('organizations.html', organizations=HostOrganization.query.order_by(HostOrganization.name).all())

@bp.route('/organizations/new', methods=['GET', 'POST'])
@admin_required
def organization_new():
    if request.method == 'POST':
        f=request.form; name=f.get('name','').strip()
        if HostOrganization.query.filter(func.lower(HostOrganization.name)==name.lower()).first():
            flash('That organization already exists.', 'danger')
        else:
            obj=HostOrganization(name=name, sector=f.get('sector',''), address=f.get('address',''), contact_email=f.get('contact_email',''), phone=f.get('phone',''))
            db.session.add(obj); db.session.flush(); audit('CREATE','host_organizations',obj.id); db.session.commit()
            flash('Organization added.', 'success'); return redirect(url_for('main.organizations'))
    return render_template('organization_form.html')

@bp.route('/opportunities')
@login_required
def opportunities():
    return render_template('opportunities.html', opportunities=InternshipOpportunity.query.order_by(InternshipOpportunity.id.desc()).all())

@bp.route('/opportunities/new', methods=['GET','POST'])
@admin_required
def opportunity_new():
    organizations=HostOrganization.query.order_by(HostOrganization.name).all()
    if request.method=='POST':
        f=request.form
        org=db.session.get(HostOrganization, f.get('organization_id',type=int))
        try: vacancies=max(1,int(f.get('vacancies','1')))
        except ValueError: vacancies=1
        if not org: flash('Select a valid host organization.', 'danger')
        else:
            obj=InternshipOpportunity(organization_id=org.id,title=f.get('title','').strip(),description=f.get('description',''),location=f.get('location',''),vacancies=vacancies)
            db.session.add(obj); db.session.flush(); audit('CREATE','internship_opportunities',obj.id); db.session.commit()
            flash('Internship opportunity created.', 'success'); return redirect(url_for('main.opportunities'))
    return render_template('opportunity_form.html', organizations=organizations)

@bp.route('/applications')
@login_required
def applications():
    return render_template('applications.html', records=Application.query.order_by(Application.id.desc()).all())
@bp.route('/placements')
@login_required
def placements():
    return render_template('placements.html', records=Placement.query.order_by(Placement.id.desc()).all())
@bp.route('/visits')
@login_required
def visits():
    return render_template('visits.html', records=Visit.query.order_by(Visit.id.desc()).all())
@bp.route('/reports')
@login_required
def reports():
    return render_template('reports.html', records=InternshipReport.query.order_by(InternshipReport.id.desc()).all())
@bp.route('/assessments')
@login_required
def assessments():
    return render_template('assessments.html', records=Assessment.query.order_by(Assessment.id.desc()).all())

@bp.app_errorhandler(403)
def forbidden(error):
    return render_template('error.html', code=403, message='You do not have permission to access this page.'), 403
@bp.app_errorhandler(404)
def not_found(error):
    return render_template('error.html', code=404, message='The requested page was not found.'), 404
