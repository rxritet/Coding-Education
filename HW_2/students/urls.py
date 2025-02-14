from django.urls import path
from .views import get_student, get_students_id

urlpatterns = [
    path('',  get_student),
    path('<int:student_id>/', get_students_id, name='get_student_id'),
]