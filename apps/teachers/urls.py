from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.TeacherCreateView.as_view(), name='teacher_create'),

    path('update/<int:id>/', views.TeacherUpdateView.as_view(), name='teacher_update'),

    path('delete/<int:id>/', views.TeacherDeleteView.as_view(), name='teacher_delete'),
]