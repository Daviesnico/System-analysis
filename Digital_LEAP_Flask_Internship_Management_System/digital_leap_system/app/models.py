from datetime import datetime, timezone
from . import db

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(180), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(30), nullable=False, default='Student', index=True)
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

class Student(db.Model):
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), unique=True, nullable=False)
    student_number = db.Column(db.String(40), unique=True, nullable=False)
    programme = db.Column(db.String(120), nullable=False)
    level = db.Column(db.String(40), nullable=False, default='Year 3')
    phone = db.Column(db.String(40), default='')
    user = db.relationship('User')

class Supervisor(db.Model):
    __tablename__ = 'supervisors'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), unique=True, nullable=False)
    department = db.Column(db.String(120), default='')
    user = db.relationship('User')

class Coordinator(db.Model):
    __tablename__ = 'coordinators'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), unique=True, nullable=False)
    office = db.Column(db.String(120), default='')
    user = db.relationship('User')

class HostOrganization(db.Model):
    __tablename__ = 'host_organizations'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), unique=True, nullable=False)
    sector = db.Column(db.String(100), default='')
    address = db.Column(db.String(250), default='')
    contact_email = db.Column(db.String(180), default='')
    phone = db.Column(db.String(40), default='')

class InternshipOpportunity(db.Model):
    __tablename__ = 'internship_opportunities'
    id = db.Column(db.Integer, primary_key=True)
    organization_id = db.Column(db.Integer, db.ForeignKey('host_organizations.id'), nullable=False)
    title = db.Column(db.String(180), nullable=False)
    description = db.Column(db.Text, default='')
    location = db.Column(db.String(180), default='')
    vacancies = db.Column(db.Integer, default=1, nullable=False)
    status = db.Column(db.String(30), default='Open', nullable=False)
    organization = db.relationship('HostOrganization')

class Application(db.Model):
    __tablename__ = 'applications'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    opportunity_id = db.Column(db.Integer, db.ForeignKey('internship_opportunities.id'), nullable=False)
    motivation = db.Column(db.Text, default='')
    status = db.Column(db.String(30), default='Pending')
    applied_on = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    student = db.relationship('Student')
    opportunity = db.relationship('InternshipOpportunity')
    __table_args__ = (db.UniqueConstraint('student_id', 'opportunity_id', name='uq_student_opportunity'),)

class Placement(db.Model):
    __tablename__ = 'placements'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), unique=True, nullable=False)
    organization_id = db.Column(db.Integer, db.ForeignKey('host_organizations.id'), nullable=False)
    supervisor_id = db.Column(db.Integer, db.ForeignKey('supervisors.id'))
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(30), default='Active')
    student = db.relationship('Student')
    organization = db.relationship('HostOrganization')

class Visit(db.Model):
    __tablename__ = 'visits'
    id = db.Column(db.Integer, primary_key=True)
    placement_id = db.Column(db.Integer, db.ForeignKey('placements.id', ondelete='CASCADE'), nullable=False)
    visit_date = db.Column(db.Date, nullable=False)
    notes = db.Column(db.Text, default='')
    outcome = db.Column(db.String(80), default='Scheduled')
    placement = db.relationship('Placement')

class InternshipReport(db.Model):
    __tablename__ = 'internship_reports'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    title = db.Column(db.String(180), nullable=False)
    file_name = db.Column(db.String(255), default='')
    submission_date = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    status = db.Column(db.String(30), default='Submitted')
    feedback = db.Column(db.Text, default='')
    student = db.relationship('Student')

class Assessment(db.Model):
    __tablename__ = 'assessments'
    id = db.Column(db.Integer, primary_key=True)
    placement_id = db.Column(db.Integer, db.ForeignKey('placements.id'), nullable=False)
    assessor_id = db.Column(db.Integer, db.ForeignKey('supervisors.id'))
    score = db.Column(db.Numeric(5, 2), default=0)
    comments = db.Column(db.Text, default='')
    assessed_on = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    placement = db.relationship('Placement')

class Notification(db.Model):
    __tablename__ = 'notifications'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    message = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

class AuditLog(db.Model):
    __tablename__ = 'audit_logs'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    action = db.Column(db.String(120), nullable=False)
    entity_name = db.Column(db.String(80), nullable=False)
    entity_id = db.Column(db.Integer)
    created_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
