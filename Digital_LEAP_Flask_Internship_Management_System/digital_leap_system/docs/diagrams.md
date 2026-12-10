# System Diagrams

## Application architecture

```mermaid
flowchart TD
    U[User / Browser] --> R[Flask routes]
    R --> A[Authentication and session checks]
    R --> T[Jinja templates and CSS]
    R --> O[Flask-SQLAlchemy ORM]
    O --> D[(SQLite demo / PostgreSQL)]
```

## Core data relationships

```mermaid
erDiagram
    USERS ||--o| STUDENTS : has
    USERS ||--o| SUPERVISORS : has
    USERS ||--o| COORDINATORS : has
    HOST_ORGANIZATIONS ||--o{ INTERNSHIP_OPPORTUNITIES : offers
    STUDENTS ||--o{ APPLICATIONS : submits
    INTERNSHIP_OPPORTUNITIES ||--o{ APPLICATIONS : receives
    STUDENTS ||--o| PLACEMENTS : receives
    HOST_ORGANIZATIONS ||--o{ PLACEMENTS : hosts
    PLACEMENTS ||--o{ VISITS : has
    STUDENTS ||--o{ INTERNSHIP_REPORTS : submits
    PLACEMENTS ||--o{ ASSESSMENTS : receives
    USERS ||--o{ NOTIFICATIONS : receives
    USERS ||--o{ AUDIT_LOGS : creates
```
