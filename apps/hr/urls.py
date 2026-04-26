from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StaffViewSet, TrainingViewSet

router = DefaultRouter()
router.register(r'staff', StaffViewSet)
router.register(r'trainings', TrainingViewSet)

urlpatterns = [
    path('', include(router.urls)),
]