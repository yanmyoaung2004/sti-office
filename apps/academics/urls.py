from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MajorViewSet, SubjectViewSet

router = DefaultRouter()
router.register(r'majors', MajorViewSet)
router.register(r'subjects', SubjectViewSet)

urlpatterns = [
    path('', include(router.urls)),
]