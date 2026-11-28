from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse, FileResponse, Http404
import qrcode
import os
from io import BytesIO
from django.conf import settings
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from .models import *
from django.views.generic import *
from apps.students.models import Student
from apps.academics.models import Subject
from apps.teachers.models import Teacher
from django.urls import reverse

def generate_student_pdf(student):
    pdf_buffer = BytesIO()
    pdf = canvas.Canvas(pdf_buffer, pagesize=A4)

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(200, 800, "Info about student")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(100, 760, f"Full name: {student.first_name} {student.last_name}")
    pdf.drawString(100, 740, f"Phone number: {student.phone_number}")
    pdf.drawString(100, 700, f"Subject: {student.subject.title}")

    if student.photo:
        photo_path = os.path.join(settings.MEDIA_ROOT, str(student.photo))
        if os.path.exists(photo_path):
            pdf.drawImage(ImageReader(photo_path), 100, 550, width=100, height=100)

    pdf.showPage()
    pdf.save()

    pdf_buffer.seek(0)  
    return pdf_buffer


def download_student_pdf(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    pdf_buffer = generate_student_pdf(student)

    if not pdf_buffer: 
        raise Http404("Something Error with creating PDF")

    return FileResponse(pdf_buffer, as_attachment=True, filename=f"{student.first_name}{student.last_name}.pdf")


def index(request):
    subjects = Subject.objects.all()
    students = Student.objects.all()

    context = {
        "subjects":subjects,
        "students":students
    }
    return render(request,'index.html',context=context)

def generate_qr(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    student_url = request.build_absolute_uri(
        reverse('student_detail', args=[student.id])
    )

    qr = qrcode.make(student_url)

    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    buffer.seek(0)

    return HttpResponse(
        buffer.getvalue(),
        content_type="image/png"
    )

def home(request):
    subject_id = request.GET.get('subject')

    students = Student.objects.select_related('subject')
    teachers = Teacher.objects.select_related('subject')
    subjects = Subject.objects.all()

    if subject_id:
        students = students.filter(subject_id=subject_id)

    teacher_map = {
        teacher.subject_id: teacher
        for teacher in teachers
    }

    for student in students:
        student.matching_teacher = teacher_map.get(student.subject_id)

    context = {
        'students': students,
        'teachers': teachers,
        'subjects': subjects,
    }

    return render(request, '../templates/index.html', context)