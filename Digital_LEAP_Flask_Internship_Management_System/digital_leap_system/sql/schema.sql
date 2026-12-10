-- Digital LEAP Internship Management System: PostgreSQL schema
CREATE TABLE users (
 id BIGSERIAL PRIMARY KEY, full_name VARCHAR(120) NOT NULL, email VARCHAR(180) NOT NULL UNIQUE,
 password_hash VARCHAR(256) NOT NULL,
 role VARCHAR(30) NOT NULL CHECK(role IN ('Student','Coordinator','Supervisor','Host','Admin')),
 is_active BOOLEAN NOT NULL DEFAULT TRUE, created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE students (
 id BIGSERIAL PRIMARY KEY, user_id BIGINT NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
 student_number VARCHAR(40) NOT NULL UNIQUE, programme VARCHAR(120) NOT NULL,
 level VARCHAR(40) NOT NULL DEFAULT 'Year 3', phone VARCHAR(40) NOT NULL DEFAULT ''
);
CREATE TABLE supervisors (
 id BIGSERIAL PRIMARY KEY, user_id BIGINT NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
 department VARCHAR(120) NOT NULL DEFAULT ''
);
CREATE TABLE coordinators (
 id BIGSERIAL PRIMARY KEY, user_id BIGINT NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
 office VARCHAR(120) NOT NULL DEFAULT ''
);
CREATE TABLE host_organizations (
 id BIGSERIAL PRIMARY KEY, name VARCHAR(180) NOT NULL UNIQUE, sector VARCHAR(100) NOT NULL DEFAULT '',
 address VARCHAR(250) NOT NULL DEFAULT '', contact_email VARCHAR(180) NOT NULL DEFAULT '', phone VARCHAR(40) NOT NULL DEFAULT ''
);
CREATE TABLE internship_opportunities (
 id BIGSERIAL PRIMARY KEY, organization_id BIGINT NOT NULL REFERENCES host_organizations(id),
 title VARCHAR(180) NOT NULL, description TEXT NOT NULL DEFAULT '', location VARCHAR(180) NOT NULL DEFAULT '',
 vacancies INTEGER NOT NULL DEFAULT 1 CHECK(vacancies>0), status VARCHAR(30) NOT NULL DEFAULT 'Open'
);
CREATE TABLE applications (
 id BIGSERIAL PRIMARY KEY, student_id BIGINT NOT NULL REFERENCES students(id),
 opportunity_id BIGINT NOT NULL REFERENCES internship_opportunities(id), motivation TEXT NOT NULL DEFAULT '',
 status VARCHAR(30) NOT NULL DEFAULT 'Pending', applied_on TIMESTAMPTZ NOT NULL DEFAULT NOW(),
 CONSTRAINT uq_student_opportunity UNIQUE(student_id,opportunity_id)
);
CREATE TABLE placements (
 id BIGSERIAL PRIMARY KEY, student_id BIGINT NOT NULL UNIQUE REFERENCES students(id),
 organization_id BIGINT NOT NULL REFERENCES host_organizations(id), supervisor_id BIGINT REFERENCES supervisors(id),
 start_date DATE NOT NULL, end_date DATE NOT NULL, status VARCHAR(30) NOT NULL DEFAULT 'Active',
 CHECK(end_date>=start_date)
);
CREATE TABLE visits (
 id BIGSERIAL PRIMARY KEY, placement_id BIGINT NOT NULL REFERENCES placements(id) ON DELETE CASCADE,
 visit_date DATE NOT NULL, notes TEXT NOT NULL DEFAULT '', outcome VARCHAR(80) NOT NULL DEFAULT 'Scheduled'
);
CREATE TABLE internship_reports (
 id BIGSERIAL PRIMARY KEY, student_id BIGINT NOT NULL REFERENCES students(id), title VARCHAR(180) NOT NULL,
 file_name VARCHAR(255) NOT NULL DEFAULT '', submission_date TIMESTAMPTZ NOT NULL DEFAULT NOW(),
 status VARCHAR(30) NOT NULL DEFAULT 'Submitted', feedback TEXT NOT NULL DEFAULT ''
);
CREATE TABLE assessments (
 id BIGSERIAL PRIMARY KEY, placement_id BIGINT NOT NULL REFERENCES placements(id),
 assessor_id BIGINT REFERENCES supervisors(id), score NUMERIC(5,2) NOT NULL DEFAULT 0 CHECK(score BETWEEN 0 AND 100),
 comments TEXT NOT NULL DEFAULT '', assessed_on TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE notifications (
 id BIGSERIAL PRIMARY KEY, user_id BIGINT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
 message TEXT NOT NULL, is_read BOOLEAN NOT NULL DEFAULT FALSE, created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE audit_logs (
 id BIGSERIAL PRIMARY KEY, user_id BIGINT REFERENCES users(id), action VARCHAR(120) NOT NULL,
 entity_name VARCHAR(80) NOT NULL, entity_id BIGINT, created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX ix_applications_status ON applications(status);
CREATE INDEX ix_placements_status ON placements(status);
CREATE INDEX ix_visits_date ON visits(visit_date);
CREATE INDEX ix_reports_student ON internship_reports(student_id);
CREATE INDEX ix_notifications_user_read ON notifications(user_id,is_read);
