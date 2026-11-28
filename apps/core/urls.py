from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path(
        'student/<int:student_id>/pdf/',
        views.download_student_pdf,
        name='download_student_pdf'
    ),

    path(
        'student/<int:student_id>/qr/',
        views.generate_qr,
        name='generate_student_qr'
    ),
]