# Global enums for statuses, roles, etc.

# User Roles
USER_ROLES = [
    ('admin', 'Admin'),
    ('staff', 'Staff'),
]

# Department Names
DEPARTMENT_NAMES = [
    ('ADMIN', 'Admin'),
    ('HR', 'HR'),
    ('FINANCE', 'Finance'),
    ('EXAM', 'Exam'),
    ('PLANNING', 'Planning'),
]

# Enquiry Status
ENQUIRY_STATUS = [
    ('NEW', 'New'),
    ('CONTACTED', 'Contacted'),
    ('FOLLOW_UP', 'Follow Up'),
    ('CONVERTED', 'Converted'),
    ('LOST', 'Lost'),
]

# Enrollment Status
ENROLLMENT_STATUS = [
    ('REG', 'Registered'),
    ('ACT', 'Active'),
    ('INT', 'Interrupted'),
    ('DRP', 'Dropped'),
    ('GRD', 'Graduated'),
]

# Invoice Status
INVOICE_STATUS = [
    ('UNPAID', 'Unpaid'),
    ('PARTIAL', 'Partial'),
    ('PAID', 'Paid'),
    ('OVERDUE', 'Overdue'),
]

# Invoice Category
INVOICE_CATEGORY = [
    ('TUITION', 'Tuition'),
    ('EXAM', 'Exam'),
]

# Payment Methods
PAYMENT_METHODS = [
    ('cash', 'Cash'),
    ('bank', 'Bank Transfer'),
    ('card', 'Card'),
]

# Exam Status
EXAM_STATUS = [
    ('PLANNED', 'Planned'),
    ('PAPER_SET', 'Paper Set'),
    ('APPROVED', 'Approved'),
    ('COMPLETED', 'Completed'),
]

# Question Paper Status
QUESTION_PAPER_STATUS = [
    ('SUBMITTED', 'Submitted'),
    ('UNDER_REVIEW', 'Under Review'),
    ('APPROVED', 'Approved'),
    ('REJECTED', 'Rejected'),
]

# Result Status
RESULT_STATUS = [
    ('GENERATED', 'Generated'),
    ('WITHHELD', 'Withheld'),
    ('RELEASED', 'Released'),
]

# Intake Status
INTAKE_STATUS = [
    ('PLAN', 'Plan'),
    ('OPEN', 'Open'),
    ('ACTIVE', 'Active'),
    ('CLOSED', 'Closed'),
]

# Academic Event Types
ACADEMIC_EVENT_TYPES = [
    ('LECTURE_START', 'Lecture Start'),
    ('EXAM', 'Exam'),
    ('HOLIDAY', 'Holiday'),
]

# Reason Codes for Status History
REASON_CODES = [
    ('FIN', 'Financial'),
    ('ACA', 'Academic'),
    ('MED', 'Medical'),
    ('REQ', 'Request'),
]

# SOP Checklist Fields
SOP_FIELDS = [
    ('contract_signed', 'Contract Signed'),
    ('id_card_issued', 'ID Card Issued'),
    ('parent_present', 'Parent Present'),
    ('student_present', 'Student Present'),
]