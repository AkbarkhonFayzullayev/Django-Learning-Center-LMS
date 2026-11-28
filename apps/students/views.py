from django.shortcuts import render,get_object_or_404
from django.views.generic import *
from .models import Student
from .forms import StudentForm
from apps.academics.models import Subject
from django.urls import reverse_lazy


class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('core:home')

def student_detail(request, id):
    student = get_object_or_404(Student, id=id)

    context = {
        "student":student,
        "subject":student.subject,
    }
    return render(request, 'students/student_detail.html', context=context)

def student_list(request, subject_id):
    students = Student.objects.filter(subject__id=subject_id)
    subjects = Subject.objects.all()

    context = {
        "students": students,
        "subjects": subjects,
    }

    return render(request, 'students/student_list.html', context)

class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('core:home')
    pk_url_kwarg = 'id'


class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'students/student_confirm_delete.html'
    pk_url_kwarg = 'id'

    def get_success_url(self):
        return reverse_lazy(
            'student_list',
            kwargs={'subject_id': self.object.subject.id}
        )