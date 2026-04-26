from rest_framework.routers import DefaultRouter
from apps.users.views import UserViewSet, DepartmentViewSet, RolePermissionViewSet
from apps.crm.views import EnquiryViewSet
from apps.academics.views import MajorViewSet, SubjectViewSet
from apps.intake.views import IntakeViewSet, AcademicEventViewSet
from apps.students.views import (
    StudentViewSet, EnrollmentViewSet, 
    EnrollmentSOPChecklistViewSet, StatusHistoryViewSet
)
from apps.finance.views import InvoiceViewSet, PaymentViewSet
from apps.exams.views import ExamViewSet, QuestionPaperViewSet, ResultViewSet
from apps.notifications.views import NotificationViewSet
from apps.hr.views import StaffViewSet, TrainingViewSet
from apps.audit.views import AuditLogViewSet

router = DefaultRouter()
# Users & Auth
router.register(r'users', UserViewSet)
router.register(r'departments', DepartmentViewSet)
router.register(r'role-permissions', RolePermissionViewSet)

# CRM
router.register(r'enquiries', EnquiryViewSet)

# Academics
router.register(r'majors', MajorViewSet)
router.register(r'subjects', SubjectViewSet)

# Intake
router.register(r'intakes', IntakeViewSet)
router.register(r'academic-events', AcademicEventViewSet)

# Students
router.register(r'students', StudentViewSet)
router.register(r'enrollments', EnrollmentViewSet)
router.register(r'sop-checklists', EnrollmentSOPChecklistViewSet)
router.register(r'status-history', StatusHistoryViewSet)

# Finance
router.register(r'invoices', InvoiceViewSet)
router.register(r'payments', PaymentViewSet)

# Exams
router.register(r'exams', ExamViewSet)
router.register(r'question-papers', QuestionPaperViewSet)
router.register(r'results', ResultViewSet)

# Notifications
router.register(r'notifications', NotificationViewSet)

# HR
router.register(r'staff', StaffViewSet)
router.register(r'trainings', TrainingViewSet)

# Audit
router.register(r'audit-logs', AuditLogViewSet)