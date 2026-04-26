from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ExamViewSet, QuestionPaperViewSet, ResultViewSet

router = DefaultRouter()
router.register(r'exams', ExamViewSet)
router.register(r'question-papers', QuestionPaperViewSet)
router.register(r'results', ResultViewSet)

urlpatterns = [
    path('', include(router.urls)),
]