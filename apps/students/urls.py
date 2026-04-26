from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    StudentViewSet, EnrollmentViewSet, 
    EnrollmentSOPChecklistViewSet, StatusHistoryViewSet
)

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'enrollments', EnrollmentViewSet)
router.register(r'sop-checklists', EnrollmentSOPChecklistViewSet)
router.register(r'status-history', StatusHistoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
]