from django.shortcuts import render
from subjects.models import Subjects


def get_subjects(request):
    subjects = Subjects.objects.all()
    return render (request, "index.html", {'subjects':subjects})

def get_subjects_id(request, subject_id):
    subject = Subject.objects.get(id=subject_id)
    return render (request, 'subject_id.html', {'subject':subject})
