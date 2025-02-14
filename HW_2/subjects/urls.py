from django.urls import path
from .views import get_subjects, get_subjects_id

urlpatterns = [
    path('',  get_subjects, name='subjects'),
    path('<int:student_id>/', get_subjects_id, name='get_subjects_id'),
]