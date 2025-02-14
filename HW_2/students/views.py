from django.shortcuts import render
from students.models import Student

def get_student(request):
    students = Student.objects.all()
    return render (request, "index.html", {'students':students})

def get_students_id(request, student_id):
    student = Student.objects.get(id=student_id)
    return render (request, 'student_id.html', {'student':student})