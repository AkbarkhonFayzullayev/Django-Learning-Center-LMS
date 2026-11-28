from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.StudentCreateView.as_view(), name='student_create'),

    path('list/<int:subject_id>/', views.student_list, name='student_list'),

    path('detail/<int:id>/', views.student_detail, name='student_detail'),

    path('update/<int:id>/', views.StudentUpdateView.as_view(), name='student_update'),

    path('delete/<int:id>/', views.StudentDeleteView.as_view(), name='student_delete'),
]