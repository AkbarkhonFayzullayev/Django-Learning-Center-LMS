from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.SubjectCreateView.as_view(), name='subject_create'),
    path('update/<int:pk>/', views.SubjectUpdateView.as_view(), name='subject_update'),
    path('delete/<int:pk>/', views.SubjectDeleteView.as_view(), name='subject_delete'),
]