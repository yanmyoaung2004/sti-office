from .models import Notification
from apps.users.models import User


class NotificationService:
    """Service class for notification-related operations"""
    
    @staticmethod
    def create_notification(user_id, title, message):
        """Create a notification for a user"""
        try:
            user = User.objects.get(id=user_id)
            notification = Notification.objects.create(
                user=user,
                title=title,
                message=message
            )
            return notification
        except User.DoesNotExist:
            return None
    
    @staticmethod
    def send_exam_reminder_notification(days_before=7):
        """Send exam reminders to teachers for exams happening in X days"""
        from django.utils import timezone
        from datetime import timedelta
        from apps.exams.models import Exam
        
        target_date = timezone.now().date() + timedelta(days=days_before)
        exams = Exam.objects.filter(exam_date=target_date)
        
        notifications_created = []
        for exam in exams:
            # Notify the teacher who submitted the question paper (if any)
            try:
                question_paper = exam.questionpaper
                if question_paper and question_paper.submitted_by:
                    notification = NotificationService.create_notification(
                        user_id=question_paper.submitted_by.id,
                        title=f"Exam Reminder: {exam.subject.name}",
                        message=f"The exam for {exam.subject.name} is scheduled for {exam.exam_date}."
                    )
                    if notification:
                        notifications_created.append(notification.id)
            except:
                # No question paper yet, maybe notify subject teachers or exam coordinators
                pass
        
        return notifications_created
    
    @staticmethod
    def send_overdue_payment_notification():
        """Send overdue payment notifications to admin/finance staff"""
        from apps.finance.models import Invoice
        from django.utils import timezone
        
        overdue_invoices = Invoice.objects.filter(
            status__in=['UNPAID', 'PARTIAL'],
            due_date__lt=timezone.now().date()
        )
        
        # Get finance department users
        from apps.users.models import User, Department
        try:
            finance_dept = Department.objects.get(name='finance')
            finance_users = User.objects.filter(department=finance_dept, role__in=['admin', 'staff'])
            
            notifications_created = []
            for invoice in overdue_invoices:
                for user in finance_users:
                    notification = NotificationService.create_notification(
                        user_id=user.id,
                        title=f"Overdue Payment: {invoice.enrollment.student.full_name}",
                        message=f"Payment for {invoice.enrollment} - Semester {invoice.semester_index} {invoice.category} is overdue. Amount due: {invoice.amount_due - invoice.amount_paid}"
                    )
                    if notification:
                        notifications_created.append(notification.id)
            
            return notifications_created
        except Department.DoesNotExist:
            return []
    
    @staticmethod
    def send_result_release_notification(result_id):
        """Notify student when their result is released"""
        from apps.exams.models import Result
        
        try:
            result = Result.objects.get(id=result_id, status='RELEASED')
            notification = NotificationService.create_notification(
                user_id=result.enrollment.student.id,  # Assuming student has a user account
                title=f"Result Released: {result.subject.name}",
                message=f"Your result for {result.subject.name} has been released. Marks: {result.marks}, Grade: {result.grade}"
            )
            return notification.id if notification else None
        except Result.DoesNotExist:
            return None
    
    @staticmethod
    def send_sop_incomplete_notification(enrollment_id):
        """Notify admin when SOP requirements are incomplete for promotion"""
        from apps.students.models import Enrollment, EnrollmentSOPChecklist
        from apps.users.models import User, Department
        
        try:
            enrollment = Enrollment.objects.get(id=enrollment_id)
            sop = enrollment.sopchecklist
            
            # Check what's missing
            missing_items = []
            if not sop.contract_signed:
                missing_items.append("Contract not signed")
            if not sop.parent_present:
                missing_items.append("Parent not present")
            
            if missing_items:
                # Notify admin/users in admin department
                try:
                    admin_dept = Department.objects.get(name='admin')
                    admin_users = User.objects.filter(department=admin_dept)
                    
                    notifications_created = []
                    for user in admin_users:
                        notification = NotificationService.create_notification(
                            user_id=user.id,
                            title=f"SOP Incomplete: {enrollment.student.full_name}",
                            message=f"SOP requirements incomplete for {enrollment}. Missing: {', '.join(missing_items)}"
                        )
                        if notification:
                            notifications_created.append(notification.id)
                    
                    return notifications_created
                except Department.DoesNotExist:
                    return []
            
            return []
        except (Enrollment.DoesNotExist, EnrollmentSOPChecklist.DoesNotExist):
            return []