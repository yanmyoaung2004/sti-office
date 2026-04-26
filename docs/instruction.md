```markdown
# InnoIgniter Edu-Core ERP — Detailed System Specification (Workflow + Data Structure)

---

# 1. SYSTEM OVERVIEW

## Objective

Build a **multi-department school ERP system** that:

- Controls the **full student lifecycle**
- Enforces **finance-dependent operations**
- Tracks **academic progression**
- Enables **cross-department coordination**
- Maintains **auditability and data integrity**

---

## Core Principle

> This is NOT a CRUD system.  
> This is a **workflow-driven control system**.

Every action must:

- Validate rules
- Update state
- Trigger side effects (notifications, logs)

---

# 2. CORE SYSTEM FLOW (HIGH LEVEL)

Enquiry
→ Student Creation
→ Enrollment into Intake
→ Invoice Generation
→ Payment
→ Activation
→ Semester Progression
→ Exam
→ Result Release (Finance-gated)
→ Graduate / Drop / Interrupt / Rejoin

---

# 3. SYSTEM MODULES

| Module               | Department       |
| -------------------- | ---------------- |
| CRM / Enquiry        | Admin            |
| Student Lifecycle    | Admin            |
| Academic Structure   | Admin / Planning |
| HR Management        | HR               |
| Finance System       | Finance          |
| Exam & Result System | Exam             |
| Intake Planning      | Planning         |
| Notification System  | Cross-system     |
| Audit System         | Cross-system     |

---

# 4. DATA STRUCTURE (ENTITY DESIGN)

---

## 4.1 USER & ACCESS CONTROL

### User

- id (U-XXXX)
- name
- email (unique)
- role (admin, staff)
- department_id

---

### Department

- id
- name (Admin, HR, Finance, Exam, Planning)

---

### RolePermission (RBAC)

- id
- role
- module (student, finance, exam, etc.)
- action (view, create, update, approve)

---

## 4.2 CRM / ENQUIRY SYSTEM

### Enquiry

- id
- name
- phone
- email
- interested_major_id
- status:
  - NEW
  - CONTACTED
  - FOLLOW_UP
  - CONVERTED
  - LOST
- follow_up_date
- notes
- created_at

---

## 4.3 ACADEMIC STRUCTURE

### Major

- id (MAJ-)
- name
- code
- total_semesters
- duration_months

---

### Subject

- id (SUB-)
- major_id
- name
- code
- semester_index
- credit_hours

---

## 4.4 INTAKE MANAGEMENT

### Intake

- id (INT-)
- major_id
- code (e.g., CS-2026-JAN)
- start_date
- end_date
- capacity
- status:
  - PLAN
  - OPEN
  - ACTIVE
  - CLOSED

---

### AcademicEvent

- id
- intake_id
- type:
  - LECTURE_START
  - EXAM
  - HOLIDAY
- date_start
- date_end

---

## 4.5 STUDENT LIFECYCLE

---

### Student

- id (STU-)
- full_name
- nrc (unique)
- email
- phone
- parent_name
- parent_phone

---

### Enrollment (CRITICAL ENTITY)

Represents student's participation in a program.

- id (ENR-)
- student_id
- intake_id
- current_semester (default: 1)
- status:
  - REG (Registered)
  - ACT (Active)
  - INT (Interrupted)
  - DRP (Dropped)
  - GRD (Graduated)

---

### EnrollmentSOPChecklist

- enrollment_id
- contract_signed (bool)
- id_card_issued (bool)
- parent_present (bool)
- student_present (bool)

---

### StatusHistory (Audit)

- id
- enrollment_id
- old_status
- new_status
- reason_code:
  - FIN
  - ACA
  - MED
  - REQ
- comments
- changed_by (user_id)
- created_at

---

## 4.6 FINANCE SYSTEM

---

### Invoice

- id (INV-)
- enrollment_id
- semester_index
- category:
  - TUITION
  - EXAM
- amount_due
- amount_paid
- status:
  - UNPAID
  - PARTIAL
  - PAID
  - OVERDUE

---

### Payment

- id (PAY-)
- invoice_id
- amount
- method (cash, bank, card)
- reference_number (unique)
- processed_by
- created_at

---

## 4.7 EXAM SYSTEM

---

### Exam

- id
- intake_id
- subject_id
- exam_date
- status:
  - PLANNED
  - PAPER_SET
  - APPROVED
  - COMPLETED

---

### QuestionPaper

- id
- exam_id
- submitted_by (teacher)
- status:
  - SUBMITTED
  - UNDER_REVIEW
  - APPROVED
  - REJECTED
- file_url

---

### Result

- id
- enrollment_id
- subject_id
- marks
- grade
- status:
  - GENERATED
  - WITHHELD
  - RELEASED

---

## 4.8 NOTIFICATION SYSTEM

### Notification

- id
- user_id
- title
- message
- is_read

---

---

# 5. CORE WORKFLOWS (DETAILED)

---

## 5.1 ENQUIRY → STUDENT CONVERSION

### Flow

1. Create enquiry
2. Follow-up tracking
3. If interested:
   - Convert to student
   - Create student record
   - Create enrollment

---

## 5.2 STUDENT ENROLLMENT

### Flow

1. Admin selects:
   - Student
   - Intake

2. Create Enrollment
3. Initialize:
   - current_semester = 1
   - status = REG

4. Generate first invoice (Semester 1 Tuition)

---

## 5.3 PAYMENT PROCESSING

### Flow

1. Finance selects invoice
2. Validate:
   - Not already paid
   - Reference number unique

3. Record payment
4. Update invoice:
   - amount_paid += payment
   - update status

---

### Activation Trigger

IF:

- Semester = 1
- Category = Tuition
- Status = PAID

THEN:

- Enrollment.status → ACT

---

## 5.4 SOP VALIDATION

Before promotion:

- contract_signed = TRUE
- parent_present = TRUE

If not:

- BLOCK progression

---

## 5.5 SEMESTER PROMOTION

### Flow

1. Check SOP
2. Check next semester invoice:
   - Must be PAID

3. If valid:
   - current_semester += 1

4. Generate next invoice

---

## 5.6 EXAM PROCESS

---

### Step 1: Exam Creation

- Link:
  - intake
  - subject

---

### Step 2: Question Paper Submission

- Teacher uploads paper
- Status = SUBMITTED

---

### Step 3: Review Process

- Change status:
  - UNDER_REVIEW → APPROVED / REJECTED

---

### Step 4: Exam Conducted

- Status = COMPLETED

---

## 5.7 RESULT PROCESSING

---

### Step 1: Generate Results

- Store marks and grade
- Status = GENERATED

---

### Step 2: Finance Check

IF:

- Student has unpaid invoice for current semester

THEN:

- Result.status = WITHHELD

ELSE:

- Result.status = RELEASED

---

## 5.8 INTERRUPT / DROPOUT

---

### Flow

1. Admin selects enrollment
2. Choose:
   - INT or DRP
   - reason_code

3. Update status

4. Create StatusHistory

5. Void future invoices

---

## 5.9 REJOIN FLOW

---

### Flow

1. Select interrupted enrollment
2. Validate:
   - Not dropped permanently

3. Reactivate:
   - status = ACT

4. Resume semester

---

# 6. SYSTEM RULES (CRITICAL)

---

## Finance Rules

- Payments are append-only (no deletion)
- Invoice status must always match amount_paid

---

## Academic Rules

- Cannot promote without SOP + payment
- Cannot release results without payment

---

## Lifecycle Rules

- Every status change must create StatusHistory

---

## Data Integrity Rules

- Use PROTECT for critical relations
- Do not allow deletion of:
  - invoices
  - payments
  - enrollments

---

# 7. NOTIFICATION TRIGGERS

| Event           | Action          |
| --------------- | --------------- |
| Exam in 7 days  | Notify teachers |
| Payment overdue | Notify admin    |
| Result released | Notify student  |
| SOP incomplete  | Notify admin    |

---

# 8. RISKS & TRADE-OFFS

---

## Strict Finance Control

- ✅ Ensures revenue
- ❌ May delay student experience

---

## Strong Validation

- ✅ Prevents errors
- ❌ Slows operations

---

## Cross-Department Dependency

- ✅ Automation
- ❌ Tight coupling

---

# 9. PRIORITY BUILD ORDER (IMPORTANT)

---

## PHASE 1 (FOUNDATION)

- Student
- Enrollment
- Invoice
- Payment
- Basic workflow

---

## PHASE 2

- Intake
- Subject
- Exam system

---

## PHASE 3

- Notifications
- Audit logs
- CRM (enquiry)

---

## PHASE 4

- Advanced analytics
- HR system

---

# 10. FINAL SUMMARY

This system is:

- A **student lifecycle engine**
- A **finance-controlled workflow system**
- A **multi-department operational platform**

If built correctly:

- It ensures **data integrity**
- It protects **revenue**
- It enables **scalable school operations**

If built incorrectly:

- It becomes **just another CRUD app**

---

# 11. Folder Structure

edu_core_erp/
│
├── manage.py
├── pyproject.toml / requirements.txt
├── .env
├── .gitignore
│
├── config/ # Project configuration (Django settings)
│ ├── **init**.py
│ ├── settings/
│ │ ├── base.py
│ │ ├── development.py
│ │ ├── production.py
│ │ └── test.py
│ ├── urls.py
│ ├── asgi.py
│ └── wsgi.py
│
├── core/ # Shared utilities (NO business logic)
│ ├── **init**.py
│ ├── models.py # BaseIDModel
│ ├── constants.py # Global enums (statuses, roles)
│ ├── exceptions.py # Custom exceptions
│ ├── permissions.py # RBAC helpers
│ ├── utils.py # Helper functions
│ ├── validators.py
│ └── mixins.py
│
├── apps/ # Domain-driven modules
│
│ ├── users/ # Auth & RBAC
│ │ ├── **init**.py
│ │ ├── models.py # User, Department, RolePermission
│ │ ├── serializers.py
│ │ ├── views.py
│ │ ├── services.py # role assignment logic
│ │ ├── permissions.py
│ │ ├── selectors.py # read queries
│ │ ├── tests/
│ │ └── urls.py
│
│ ├── crm/ # Enquiry / lead system
│ │ ├── models.py # Enquiry
│ │ ├── serializers.py
│ │ ├── views.py
│ │ ├── services.py # convert enquiry → student
│ │ ├── selectors.py
│ │ ├── tests/
│ │ └── urls.py
│
│ ├── academics/ # Academic structure
│ │ ├── models.py # Major, Subject
│ │ ├── serializers.py
│ │ ├── views.py
│ │ ├── services.py # subject assignment logic
│ │ ├── selectors.py
│ │ ├── tests/
│ │ └── urls.py
│
│ ├── intake/ # Intake & planning
│ │ ├── models.py # Intake, AcademicEvent
│ │ ├── serializers.py
│ │ ├── views.py
│ │ ├── services.py # intake lifecycle logic
│ │ ├── selectors.py
│ │ ├── tests/
│ │ └── urls.py
│
│ ├── students/ # Student & enrollment lifecycle
│ │ ├── models.py # Student, Enrollment, SOPChecklist, StatusHistory
│ │ ├── serializers.py
│ │ ├── views.py
│ │ ├── services.py # enroll, promote, interrupt, rejoin
│ │ ├── selectors.py
│ │ ├── signals.py # optional (light use only)
│ │ ├── tests/
│ │ └── urls.py
│
│ ├── finance/ # Billing & payments
│ │ ├── models.py # Invoice, Payment
│ │ ├── serializers.py
│ │ ├── views.py
│ │ ├── services.py # process_payment, invoice generation
│ │ ├── selectors.py
│ │ ├── tests/
│ │ └── urls.py
│
│ ├── exams/ # Exam & results system
│ │ ├── models.py # Exam, QuestionPaper, Result
│ │ ├── serializers.py
│ │ ├── views.py
│ │ ├── services.py # result generation, release logic
│ │ ├── selectors.py
│ │ ├── tests/
│ │ └── urls.py
│
│ ├── notifications/ # Notification engine
│ │ ├── models.py # Notification
│ │ ├── services.py # send_notification()
│ │ ├── tasks.py # async (Celery / RQ)
│ │ ├── selectors.py
│ │ └── tests/
│
│ ├── hr/ # HR system (extend later)
│ │ ├── models.py # Staff, roles, etc.
│ │ ├── services.py
│ │ ├── selectors.py
│ │ └── tests/
│
│ ├── audit/ # System-wide logging
│ │ ├── models.py # AuditLog (optional global)
│ │ ├── services.py
│ │ └── tests/
│
│
├── api/ # API layer (aggregation)
│ ├── **init**.py
│ ├── router.py # DRF router
│ ├── urls.py # include all app routes
│ └── pagination.py
│
├── scripts/ # Dev / maintenance scripts
│ ├── seed_data.py
│ ├── create_admin.py
│ └── reset_db.py
│
├── tests/ # Integration tests
│ ├── conftest.py
│ ├── test_payment_flow.py
│ ├── test_enrollment_flow.py
│ └── test_exam_flow.py
│
└── docs/ # Documentation (MD files)
├── architecture.md
├── workflows.md
├── api_spec.md
└── data_dictionary.md
```
