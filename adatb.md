```mermaid
erDiagram
   erDiagram
    USERS ||--o{ EXAMS : "examiner_id"
    USERS ||--o{ AUDIT_LOGS : "user_id"
    STUDENTS ||--o{ EXAMS : "student_id"
    SUBJECTS ||--o{ TICKETS : "subject_id"
    SUBJECTS ||--o{ EXAMS : "subject_id"
    TICKETS ||--o{ EXAMS : "ticket_id"

    USERS {
        int id PK
        string username UK
        string password_hash
        string role
    }

    STUDENTS {
        int id PK
        string neptun UK
        string first_name
        string last_name
        string program
        string email
    }

    SUBJECTS {
        int id PK
        string code
        string name
        string instructor
    }

    TICKETS {
        int id PK
        int subject_id FK
        string title
        string description
        int ord
    }

    EXAMS {
        int id PK
        int student_id FK
        int subject_id FK
        int ticket_id FK
        int examiner_id FK
        int grade
        string comment
        timestamp created_at
    }

    AUDIT_LOGS {
        int id PK
        int user_id FK
        string action
        string entity
        int entity_id
        timestamp timestamp
        jsonb details
    } 
```
