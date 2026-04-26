from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import IntakeViewSet, AcademicEventViewSet

router = DefaultRouter()
router.register(r'intakes', IntakeViewSet)
router.register(r'academic-events', AcademicEventViewSet)

urlpatterns = [
    path('', include(router.urls)),
]