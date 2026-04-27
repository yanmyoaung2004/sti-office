# InnoIgniter Edu-Core ERP API Documentation

This document provides an overview of all available API endpoints in the InnoIgniter Edu-Core ERP system.

## Base URL

All API endpoints are prefixed with `/api/v1/`.

## Authentication

The API uses JWT (JSON Web Token) authentication. You can authenticate using:

- Session authentication (via Django admin login)
- JWT authentication (via `JWTAuthentication`)

Include the authentication token in the request header:

```
Authorization: Bearer <your_jwt_token>
```

## Response Format

All API responses are in JSON format with a standardized structure:

```json
{
  "status": "success|fail|error",
  "code": "HTTP status code",
  "message": "Response message",
  "data": "Response data"
}
```

---

## 1. Users & Authentication

### User Model

- `id` (string): User ID (U-XXXX)
- `username` (string): Username
- `email` (string): Email address
- `first_name` (string): First name
- `last_name` (string): Last name
- `role` (string): User role (admin, staff)
- `department` (object): Department object
- `is_active` (boolean): Active status
- `date_joined` (datetime): Date user joined

### Endpoints

#### POST /api/v1/users/register/

Register a new user.

- **Permissions**: AllowAny
- **Request Body**:
  ```json
  {
    "username": "johndoe",
    "email": "john@example.com",
    "password": "securepassword",
    "password_confirm": "securepassword",
    "first_name": "John",
    "last_name": "Doe",
    "role": "admin"
  }
  ```
- **Response**:
  ```json
  {
    "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "id": "US-001",
      "username": "johndoe",
      "email": "john@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "role": "admin",
      "department": null,
      "is_active": true,
      "date_joined": "2026-04-27T03:03:32.964270Z"
    },
    "token_type": "Bearer"
  }
  ```

#### POST /api/v1/users/login/

Login with email and password.

- **Permissions**: AllowAny
- **Request Body**:
  ```json
  {
    "email": "john@example.com",
    "password": "securepassword"
  }
  ```
- **Response**:
  ```json
  {
    "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "id": "US-001",
      "username": "johndoe",
      "email": "john@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "role": "admin",
      "department": null,
      "is_active": true,
      "date_joined": "2026-04-27T03:03:32.964270Z"
    },
    "token_type": "Bearer"
  }
  ```

#### POST /api/v1/users/refresh/

Refresh JWT access token.

- **Permissions**: AllowAny
- **Request Body**:
  ```json
  {
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }
  ```
- **Response**:
  ```json
  {
    "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "id": "US-001",
      "username": "johndoe",
      "email": "john@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "role": "admin",
      "department": null,
      "is_active": true,
      "date_joined": "2026-04-27T03:03:32.964270Z"
    },
    "token_type": "Bearer"
  }
  ```

#### POST /api/v1/users/logout/

Logout and blacklist refresh token.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }
  ```
- **Response**:
  ```json
  {
    "message": "Successfully logged out"
  }
  ```

#### GET /api/v1/users/me/

Get current logged-in user details.

- **Permissions**: IsAuthenticated
- **Response**:
  ```json
  {
    "id": "US-001",
    "username": "johndoe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "admin",
    "department": null,
    "is_active": true,
    "date_joined": "2026-04-27T03:03:32.964270Z"
  }
  ```

#### GET /api/v1/users/

List all users.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `role` (optional): Filter by role
  - `department` (optional): Filter by department ID

## Response Format

All API responses are in JSON format.

---

## 2. Departments

### Department Model

- `id` (string): Department ID
- `name` (string): Department name (Admin, HR, Finance, Exam, Planning)

### Endpoints

#### GET /api/v1/departments/

List all departments.

- **Permissions**: IsAuthenticated

#### POST /api/v1/departments/

Create a new department.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "name": "Finance"
  }
  ```

#### GET /api/v1/departments/{id}/

Retrieve a specific department.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/departments/{id}/

Update a department.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/departments/{id}/

Delete a department.

- **Permissions**: IsAuthenticated

---

## 3. Role Permissions

### RolePermission Model

- `id` (string): Permission ID
- `role` (string): Role (admin, staff)
- `module` (string): Module name (student, finance, exam, etc.)
- `action` (string): Action (view, create, update, approve)

### Endpoints

#### GET /api/v1/role-permissions/

List all role permissions.

- **Permissions**: IsAuthenticated

#### POST /api/v1/role-permissions/

Create a new role permission.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "role": "staff",
    "module": "finance",
    "action": "approve"
  }
  ```

#### GET /api/v1/role-permissions/{id}/

Retrieve a specific role permission.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/role-permissions/{id}/

Update a role permission.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/role-permissions/{id}/

Delete a role permission.

- **Permissions**: IsAuthenticated

---

## 4. CRM / Enquiries

### Enquiry Model

- `id` (string): Enquiry ID
- `name` (string): Enquirer name
- `phone` (string): Phone number
- `email` (string): Email address
- `interested_major` (object): Major object
- `status` (string): Status (NEW, CONTACTED, FOLLOW_UP, CONVERTED, LOST)
- `follow_up_date` (date): Follow-up date
- `notes` (text): Notes
- `created_at` (datetime): Creation timestamp

### Endpoints

#### GET /api/v1/enquiries/

List all enquiries.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `status` (optional): Filter by status
  - `major` (optional): Filter by major ID

#### POST /api/v1/enquiries/

Create a new enquiry.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "name": "John Smith",
    "phone": "+1234567890",
    "email": "john@example.com",
    "interested_major_id": 1,
    "status": "NEW",
    "follow_up_date": "2026-05-01",
    "notes": "Interested in CS program"
  }
  ```

#### GET /api/v1/enquiries/{id}/

Retrieve a specific enquiry.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/enquiries/{id}/

Update an enquiry.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/enquiries/{id}/

Delete an enquiry.

- **Permissions**: IsAuthenticated

#### POST /api/v1/enquiries/{id}/convert_to_student/

Convert an enquiry to a student and create enrollment.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "student": {
      "full_name": "John Smith",
      "nrc": "1234567890",
      "email": "john@example.com",
      "phone": "+1234567890",
      "parent_name": "Jane Smith",
      "parent_phone": "+0987654321"
    },
    "intake_id": 1
  }
  ```
- **Response**:
  ```json
  {
    "message": "Enquiry converted to student successfully",
    "student_id": "STU-001",
    "enrollment_id": "ENR-001"
  }
  ```

---

## 5. Academics

### Major Model

- `id` (string): Major ID (MAJ-)
- `name` (string): Major name
- `code` (string): Major code
- `total_semesters` (integer): Total semesters
- `duration_months` (integer): Duration in months

### Subject Model

- `id` (string): Subject ID (SUB-)
- `major` (object): Major object
- `name` (string): Subject name
- `code` (string): Subject code
- `semester_index` (integer): Semester number
- `credit_hours` (integer): Credit hours

### Endpoints

#### GET /api/v1/majors/

List all majors.

- **Permissions**: IsAuthenticated

#### POST /api/v1/majors/

Create a new major.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "name": "Computer Science",
    "code": "CS",
    "total_semesters": 8,
    "duration_months": 48
  }
  ```

#### GET /api/v1/majors/{id}/

Retrieve a specific major.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/majors/{id}/

Update a major.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/majors/{id}/

Delete a major.

- **Permissions**: IsAuthenticated

#### GET /api/v1/subjects/

List all subjects.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `major` (optional): Filter by major ID
  - `semester` (optional): Filter by semester index

#### POST /api/v1/subjects/

Create a new subject.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "major_id": 1,
    "name": "Introduction to Programming",
    "code": "CS101",
    "semester_index": 1,
    "credit_hours": 3
  }
  ```

#### GET /api/v1/subjects/{id}/

Retrieve a specific subject.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/subjects/{id}/

Update a subject.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/subjects/{id}/

Delete a subject.

- **Permissions**: IsAuthenticated

---

## 6. Intake Management

### Intake Model

- `id` (string): Intake ID (INT-)
- `major` (object): Major object
- `code` (string): Intake code (e.g., CS-2026-JAN)
- `start_date` (date): Start date
- `end_date` (date): End date
- `capacity` (integer): Maximum capacity
- `status` (string): Status (PLAN, OPEN, ACTIVE, CLOSED)

### AcademicEvent Model

- `id` (string): Event ID
- `intake` (object): Intake object
- `event_type` (string): Type (LECTURE_START, EXAM, HOLIDAY)
- `date_start` (date): Start date
- `date_end` (date): End date (optional)

### Endpoints

#### GET /api/v1/intakes/

List all intakes.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `major` (optional): Filter by major ID
  - `status` (optional): Filter by status

#### POST /api/v1/intakes/

Create a new intake.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "major_id": 1,
    "code": "CS-2026-JAN",
    "start_date": "2026-01-15",
    "end_date": "2026-05-15",
    "capacity": 100,
    "status": "PLAN"
  }
  ```

#### GET /api/v1/intakes/{id}/

Retrieve a specific intake.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/intakes/{id}/

Update an intake.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/intakes/{id}/

Delete an intake.

- **Permissions**: IsAuthenticated

#### POST /api/v1/intakes/{id}/open_intake/

Open an intake (change status from PLAN to OPEN).

- **Permissions**: IsAuthenticated
- **Response**:
  ```json
  {
    "status": "intake opened"
  }
  ```

#### POST /api/v1/intakes/{id}/close_intake/

Close an intake (change status from OPEN to CLOSED).

- **Permissions**: IsAuthenticated
- **Response**:
  ```json
  {
    "status": "intake closed"
  }
  ```

#### GET /api/v1/academic-events/

List all academic events.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `intake` (optional): Filter by intake ID
  - `event_type` (optional): Filter by event type

#### POST /api/v1/academic-events/

Create a new academic event.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "intake_id": 1,
    "event_type": "LECTURE_START",
    "date_start": "2026-01-15",
    "date_end": "2026-01-15"
  }
  ```

#### GET /api/v1/academic-events/{id}/

Retrieve a specific academic event.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/academic-events/{id}/

Update an academic event.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/academic-events/{id}/

Delete an academic event.

- **Permissions**: IsAuthenticated

---

## 7. Student Lifecycle

### Student Model

- `id` (string): Student ID (STU-)
- `full_name` (string): Full name
- `nrc` (string): National Registration Card (unique)
- `email` (string): Email address
- `phone` (string): Phone number
- `parent_name` (string): Parent name
- `parent_phone` (string): Parent phone

### Enrollment Model

- `id` (string): Enrollment ID (ENR-)
- `student` (object): Student object
- `intake` (object): Intake object
- `current_semester` (integer): Current semester (default: 1)
- `status` (string): Status (REG, ACT, INT, DRP, GRD)

### EnrollmentSOPChecklist Model

- `id` (string): Checklist ID (same as enrollment_id)
- `enrollment` (object): Enrollment object
- `contract_signed` (boolean): Contract signed
- `id_card_issued` (boolean): ID card issued
- `parent_present` (boolean): Parent present at enrollment
- `student_present` (boolean): Student present at enrollment

### StatusHistory Model

- `id` (string): History ID
- `enrollment` (object): Enrollment object
- `old_status` (string): Previous status
- `new_status` (string): New status
- `reason_code` (string): Reason (FIN, ACA, MED, REQ)
- `comments` (text): Comments
- `changed_by` (object): User who made the change
- `created_at` (datetime): Timestamp

### Endpoints

#### GET /api/v1/students/

List all students.

- **Permissions**: IsAuthenticated

#### POST /api/v1/students/

Create a new student.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "full_name": "John Smith",
    "nrc": "1234567890",
    "email": "john@example.com",
    "phone": "+1234567890",
    "parent_name": "Jane Smith",
    "parent_phone": "+0987654321"
  }
  ```

#### GET /api/v1/students/{id}/

Retrieve a specific student.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/students/{id}/

Update a student.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/students/{id}/

Delete a student.

- **Permissions**: IsAuthenticated

#### GET /api/v1/enrollments/

List all enrollments.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `student` (optional): Filter by student ID
  - `intake` (optional): Filter by intake ID
  - `status` (optional): Filter by status

#### POST /api/v1/enrollments/

Create a new enrollment.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "student_id": "STU-001",
    "intake_id": "INT-001"
  }
  ```
- **Note**: Automatically creates EnrollmentSOPChecklist

#### GET /api/v1/enrollments/{id}/

Retrieve a specific enrollment.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/enrollments/{id}/

Update an enrollment.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/enrollments/{id}/

Delete an enrollment.

- **Permissions**: IsAuthenticated

#### POST /api/v1/enrollments/{id}/activate/

Activate enrollment after first tuition payment.

- **Permissions**: IsAuthenticated
- **Checks**: Semester 1 tuition invoice must be PAID
- **Response**:
  ```json
  {
    "status": "enrollment activated"
  }
  ```

#### POST /api/v1/enrollments/{id}/promote/

Promote student to next semester.

- **Permissions**: IsAuthenticated
- **Checks**:
  - SOP checklist: contract_signed AND parent_present must be TRUE
  - Next semester tuition invoice must be PAID
- **Response**:
  ```json
  {
    "status": "promoted to semester 2"
  }
  ```

#### POST /api/v1/enrollments/{id}/interrupt/

Interrupt enrollment.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "reason_code": "MED",
    "comments": "Medical leave"
  }
  ```
- **Checks**: reason_code must be valid (FIN, ACA, MED, REQ)
- **Actions**: Voids future invoices
- **Response**:
  ```json
  {
    "status": "enrollment interrupted"
  }
  ```

#### POST /api/v1/enrollments/{id}/dropout/

Drop enrollment permanently.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "reason_code": "REQ",
    "comments": "Requested withdrawal"
  }
  ```
- **Checks**: reason_code must be valid (FIN, ACA, MED, REQ)
- **Actions**: Voids all future invoices
- **Response**:
  ```json
  {
    "status": "enrollment dropped"
  }
  ```

#### POST /api/v1/enrollments/{id}/rejoin/

Rejoin after interruption.

- **Permissions**: IsAuthenticated
- **Checks**:
  - Enrollment status must be INT (Interrupted)
  - SOP checklist: contract_signed AND parent_present must be TRUE
- **Response**:
  ```json
  {
    "status": "enrollment rejoined"
  }
  ```

#### GET /api/v1/sop-checklists/

List all SOP checklists.

- **Permissions**: IsAuthenticated

#### GET /api/v1/sop-checklists/{id}/

Retrieve a specific SOP checklist.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/sop-checklists/{id}/

Update a SOP checklist.

- **Permissions**: IsAuthenticated

#### PATCH /api/v1/sop-checklists/{id}/update_checklist/

Update specific fields in SOP checklist.

- **Permissions**: IsAuthenticated
- **Request Body** (partial update allowed):
  ```json
  {
    "contract_signed": true,
    "parent_present": true
  }
  ```
- **Response**:
  ```json
  {
    "status": "SOP checklist updated"
  }
  ```

#### DELETE /api/v1/sop-checklists/{id}/

Delete a SOP checklist.

- **Permissions**: IsAuthenticated

#### GET /api/v1/status-history/

List all status history records.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `enrollment` (optional): Filter by enrollment ID

#### GET /api/v1/status-history/{id}/

Retrieve a specific status history record.

- **Permissions**: IsAuthenticated

---

## 8. Finance System

### Invoice Model

- `id` (string): Invoice ID (INV-)
- `enrollment` (object): Enrollment object
- `semester_index` (integer): Semester number
- `category` (string): Category (TUITION, EXAM)
- `amount_due` (decimal): Amount due
- `amount_paid` (decimal): Amount paid
- `status` (string): Status (UNPAID, PARTIAL, PAID, OVERDUE)
- `due_date` (date): Due date (optional)

### Payment Model

- `id` (string): Payment ID (PAY-)
- `invoice` (object): Invoice object
- `amount` (decimal): Payment amount
- `method` (string): Method (cash, bank, card)
- `reference_number` (string): Unique reference number
- `processed_by` (object): User who processed
- `created_at` (datetime): Timestamp

### Endpoints

#### GET /api/v1/invoices/

List all invoices.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `enrollment` (optional): Filter by enrollment ID
  - `status` (optional): Filter by status
  - `category` (optional): Filter by category
  - `semester` (optional): Filter by semester index

#### POST /api/v1/invoices/

Create a new invoice.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "enrollment_id": "ENR-001",
    "semester_index": 1,
    "category": "TUITION",
    "amount_due": "1000.00",
    "due_date": "2026-02-15"
  }
  ```

#### GET /api/v1/invoices/{id}/

Retrieve a specific invoice.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/invoices/{id}/

Update an invoice.

- **Permissions**: IsAuthenticated
- **Note**: amount_paid and status are auto-calculated

#### DELETE /api/v1/invoices/{id}/

Delete an invoice.

- **Permissions**: IsAuthenticated

#### POST /api/v1/invoices/generate_semester_invoices/

Generate invoices for a semester for multiple enrollments.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "enrollment_ids": ["ENR-001", "ENR-002"],
    "semester_index": 2,
    "category": "TUITION",
    "amount_due": "1000.00"
  }
  ```
- **Response**:
  ```json
  {
    "message": "Generated 2 invoices",
    "invoice_ids": ["INV-001", "INV-002"]
  }
  ```

#### GET /api/v1/payments/

List all payments.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `invoice` (optional): Filter by invoice ID

#### POST /api/v1/payments/

Process a payment.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "invoice_id": "INV-001",
    "amount": "1000.00",
    "method": "bank",
    "reference_number": "REF-123456"
  }
  ```
- **Validation**:
  - Reference number must be unique
  - Invoice must not be already PAID
  - Payment amount must not exceed remaining balance
- **Actions**:
  - Updates invoice amount_paid and status
  - If semester 1 tuition is PAID, activates enrollment
- **Response**:
  ```json
  {
    "id": "PAY-001",
    "invoice": "INV-001",
    "amount": "1000.00",
    "method": "bank",
    "reference_number": "REF-123456",
    "processed_by": 1,
    "processed_by_name": "Admin User",
    "created_at": "2026-01-15T10:30:00Z"
  }
  ```

#### GET /api/v1/payments/{id}/

Retrieve a specific payment.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/payments/{id}/

Update a payment.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/payments/{id}/

Delete a payment.

- **Permissions**: IsAuthenticated

#### GET /api/v1/payments/overdue/

Get all overdue invoices (UNPAID/PARTIAL with due_date < today).

- **Permissions**: IsAuthenticated
- **Response**: List of overdue invoices

---

## 9. Exam System

### Exam Model

- `id` (string): Exam ID
- `intake` (object): Intake object
- `subject` (object): Subject object
- `exam_date` (date): Exam date
- `status` (string): Status (PLANNED, PAPER_SET, APPROVED, COMPLETED)

### QuestionPaper Model

- `id` (string): Question paper ID
- `exam` (object): Exam object
- `submitted_by` (object): User who submitted
- `status` (string): Status (SUBMITTED, UNDER_REVIEW, APPROVED, REJECTED)
- `file_url` (string): URL to question paper file

### Result Model

- `id` (string): Result ID
- `enrollment` (object): Enrollment object
- `subject` (object): Subject object
- `marks` (decimal): Marks obtained
- `grade` (string): Grade (e.g., A, B, C)
- `status` (string): Status (GENERATED, WITHHELD, RELEASED)
- `published_at` (datetime): Publication timestamp

### Endpoints

#### GET /api/v1/exams/

List all exams.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `intake` (optional): Filter by intake ID
  - `subject` (optional): Filter by subject ID
  - `status` (optional): Filter by status

#### POST /api/v1/exams/

Create a new exam.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "intake_id": "INT-001",
    "subject_id": "SUB-001",
    "exam_date": "2026-06-15",
    "status": "PLANNED"
  }
  ```

#### GET /api/v1/exams/{id}/

Retrieve a specific exam.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/exams/{id}/

Update an exam.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/exams/{id}/

Delete an exam.

- **Permissions**: IsAuthenticated

#### POST /api/v1/exams/{id}/set_paper/

Mark exam as having question paper set.

- **Permissions**: IsAuthenticated
- **Checks**: Exam status must be PLANNED
- **Response**:
  ```json
  {
    "status": "question paper set"
  }
  ```

#### POST /api/v1/exams/{id}/approve_paper/

Approve question paper for exam.

- **Permissions**: IsAuthenticated
- **Checks**: Exam status must be PAPER_SET
- **Response**:
  ```json
  {
    "status": "exam approved"
  }
  ```

#### GET /api/v1/question-papers/

List all question papers.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `exam` (optional): Filter by exam ID
  - `status` (optional): Filter by status

#### POST /api/v1/question-papers/

Create a new question paper.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "exam_id": 1,
    "submitted_by": 1,
    "file_url": "https://example.com/papers/exam1.pdf"
  }
  ```

#### GET /api/v1/question-papers/{id}/

Retrieve a specific question paper.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/question-papers/{id}/

Update a question paper.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/question-papers/{id}/

Delete a question paper.

- **Permissions**: IsAuthenticated

#### POST /api/v1/question-papers/{id}/review/

Review question paper (approve or reject).

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "action": "approve"
  }
  ```
- **Checks**: Status must be SUBMITTED
- **Actions**: Changes status to APPROVED or REJECTED
- **Response**:
  ```json
  {
    "status": "question paper approved"
  }
  ```

#### GET /api/v1/results/

List all results.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `enrollment` (optional): Filter by enrollment ID
  - `subject` (optional): Filter by subject ID
  - `status` (optional): Filter by status

#### POST /api/v1/results/

Create a new result.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "enrollment_id": "ENR-001",
    "subject_id": "SUB-001",
    "marks": 85.5,
    "grade": "A"
  }
  ```

#### GET /api/v1/results/{id}/

Retrieve a specific result.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/results/{id}/

Update a result.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/results/{id}/

Delete a result.

- **Permissions**: IsAuthenticated

#### POST /api/v1/results/{id}/release/

Release result after finance check.

- **Permissions**: IsAuthenticated
- **Checks**:
  - Result status must be GENERATED
  - Student must have no UNPAID/PARTIAL invoices for current semester
- **Actions**:
  - If unpaid invoices exist: status = WITHHELD
  - If all paid: status = RELEASED, published_at = now
- **Response**:
  ```json
  {
    "status": "result released"
  }
  ```
  OR
  ```json
  {
    "status": "result withheld",
    "reason": "Unpaid invoice found: INV-001"
  }
  ```

#### GET /api/v1/results/withheld/

Get all withheld results.

- **Permissions**: IsAuthenticated
- **Response**: List of withheld results

---

## 10. Notification System

### Notification Model

- `id` (string): Notification ID
- `user` (object): User object
- `title` (string): Notification title
- `message` (text): Notification message
- `is_read` (boolean): Read status
- `created_at` (datetime): Timestamp

### Endpoints

#### GET /api/v1/notifications/

List current user's notifications.

- **Permissions**: IsAuthenticated

#### POST /api/v1/notifications/

Create a new notification.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "user_id": 1,
    "title": "Exam Reminder",
    "message": "Exam for CS101 is scheduled for 2026-06-15"
  }
  ```

#### GET /api/v1/notifications/{id}/

Retrieve a specific notification.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/notifications/{id}/

Update a notification.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/notifications/{id}/

Delete a notification.

- **Permissions**: IsAuthenticated

#### PATCH /api/v1/notifications/{id}/mark_as_read/

Mark notification as read.

- **Permissions**: IsAuthenticated
- **Response**:
  ```json
  {
    "status": "notification marked as read"
  }
  ```

#### PATCH /api/v1/notifications/mark_all_as_read/

Mark all user notifications as read.

- **Permissions**: IsAuthenticated
- **Response**:
  ```json
  {
    "status": "all notifications marked as read"
  }
  ```

#### GET /api/v1/notifications/unread_count/

Get count of unread notifications for current user.

- **Permissions**: IsAuthenticated
- **Response**:
  ```json
  {
    "unread_count": 5
  }
  ```

#### POST /api/v1/notifications/send_exam_reminder/

Trigger exam reminder notifications.

- **Permissions**: IsAuthenticated
- **Request Body** (optional):
  ```json
  {
    "days_before": 7
  }
  ```
- **Response**:
  ```json
  {
    "message": "Exam reminders sent for exams in 7 days",
    "notification_ids": [1, 2, 3]
  }
  ```

#### POST /api/v1/notifications/send_overdue_notifications/

Trigger overdue payment notifications to finance/admin.

- **Permissions**: IsAuthenticated
- **Response**:
  ```json
  {
    "message": "Overdue payment notifications sent",
    "notification_ids": [4, 5, 6]
  }
  ```

---

## 11. HR System

### Staff Model

- `id` (string): Staff ID
- `user` (object): User object
- `employee_id` (string): Unique employee ID
- `department` (object): Department object
- `position` (string): Position/role
- `hire_date` (date): Hire date
- `is_active` (boolean): Active status

### Training Model

- `id` (string): Training ID
- `staff` (object): Staff object
- `title` (string): Training title
- `description` (text): Training description
- `start_date` (date): Start date
- `end_date` (date): End date (optional)
- `completed` (boolean): Completion status

### Endpoints

#### GET /api/v1/staff/

List all staff members.

- **Permissions**: IsAuthenticated

#### POST /api/v1/staff/

Create a new staff member.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "user_id": 1,
    "employee_id": "EMP-001",
    "department_id": 1,
    "position": "Lecturer",
    "hire_date": "2026-01-01",
    "is_active": true
  }
  ```

#### GET /api/v1/staff/{id}/

Retrieve a specific staff member.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/staff/{id}/

Update a staff member.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/staff/{id}/

Delete a staff member.

- **Permissions**: IsAuthenticated

#### GET /api/v1/trainings/

List all trainings.

- **Permissions**: IsAuthenticated

#### POST /api/v1/trainings/

Create a new training.

- **Permissions**: IsAuthenticated
- **Request Body**:
  ```json
  {
    "staff_id": 1,
    "title": "Teaching Methodology",
    "description": "Advanced teaching techniques",
    "start_date": "2026-02-01",
    "end_date": "2026-02-05",
    "completed": false
  }
  ```

#### GET /api/v1/trainings/{id}/

Retrieve a specific training.

- **Permissions**: IsAuthenticated

#### PUT /api/v1/trainings/{id}/

Update a training.

- **Permissions**: IsAuthenticated

#### DELETE /api/v1/trainings/{id}/

Delete a training.

- **Permissions**: IsAuthenticated

---

## 12. Audit System

### AuditLog Model

- `id` (string): Audit log ID
- `user` (object): User who performed action (nullable)
- `action` (string): Action (CREATE, UPDATE, DELETE, etc.)
- `model_name` (string): Name of affected model
- `object_id` (string): ID of affected object
- `object_repr` (string): String representation of object
- `changes` (JSON): Changes made
- `timestamp` (datetime): Timestamp
- `ip_address` (string): IP address (nullable)
- `user_agent` (text): User agent (optional)

### Endpoints

#### GET /api/v1/audit-logs/

List all audit logs.

- **Permissions**: IsAuthenticated
- **Query Parameters**:
  - `user` (optional): Filter by user ID
  - `action` (optional): Filter by action
  - `model_name` (optional): Filter by model name
  - `start_date` (optional): Filter by start date
  - `end_date` (optional): Filter by end date

#### GET /api/v1/audit-logs/{id}/

Retrieve a specific audit log.

- **Permissions**: IsAuthenticated

---

## Error Responses

All error responses follow this format:

```json
{
  "error": "Error message describing what went wrong"
}
```

### Common Error Codes

- `400 Bad Request`: Invalid request data or validation failed
- `401 Unauthorized`: Authentication required or failed
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found
- `409 Conflict`: Resource conflict (e.g., duplicate reference number)
- `500 Internal Server Error`: Server-side error

---

## Workflow Examples

### Complete Student Enrollment Flow

1. **Create Intake** (if not exists)

   ```
   POST /api/intakes/
   ```

2. **Create Student**

   ```
   POST /api/students/
   ```

3. **Create Enrollment**

   ```
   POST /api/enrollments/
   ```

4. **Generate First Invoice**

   ```
   POST /api/invoices/
   ```

5. **Process Payment**

   ```
   POST /api/payments/
   ```

6. **Activate Enrollment** (automatic if semester 1 tuition paid)

   ```
   POST /api/enrollments/{id}/activate/
   ```

7. **Complete SOP Checklist**

   ```
   PATCH /api/sop-checklists/{id}/update_checklist/
   ```

8. **Promote to Next Semester**
   ```
   POST /api/enrollments/{id}/promote/
   ```

### Exam & Result Flow

1. **Create Exam**

   ```
   POST /api/exams/
   ```

2. **Set Question Paper**

   ```
   POST /api/exams/{id}/set_paper/
   ```

3. **Submit Question Paper**

   ```
   POST /api/question-papers/
   ```

4. **Review Question Paper**

   ```
   POST /api/question-papers/{id}/review/
   ```

5. **Conduct Exam**

   ```
   PUT /api/exams/{id}/ (status: COMPLETED)
   ```

6. **Generate Results**

   ```
   POST /api/results/
   ```

7. **Release Results** (finance check automatic)
   ```
   POST /api/results/{id}/release/
   ```

---

## Rate Limiting

The API implements rate limiting to prevent abuse:

- 100 requests per minute for authenticated users
- 10 requests per minute for unauthenticated users

## Pagination

List endpoints use pagination with 20 items per page by default. Use `page` and `page_size` query parameters:

```
GET /api/students/?page=2&page_size=50
```

Response includes pagination metadata:

```json
{
  "count": 100,
  "next": "http://api.example.com/api/students/?page=2",
  "previous": null,
  "results": [...]
}
```

---

## Filtering and Searching

Most list endpoints support filtering by related fields:

```
GET /api/enrollments/?student=STU-001&status=ACT
GET /api/invoices/?category=TUITION&status=PAID
GET /api/exams/?intake=INT-001&status=COMPLETED
```

---

## Date Format

All dates use ISO 8601 format: `YYYY-MM-DD`

Example: `2026-01-15`

---

## Versioning

API version is included in the URL path: `/api/v1/`

Current version: v1 (implicit in `/api/`)

---

## Support

For issues or questions, contact the system administrator or refer to the project documentation.

---

_Last updated: April 2026_
