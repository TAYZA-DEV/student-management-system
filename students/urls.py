from django.urls import path
from . import views

urlpatterns = [
    path('api/students/', views.student_api, name='student_api'),
    path('api/students/<int:student_id>/', views.student_update_api, name='student_update_api'),
    path('api/students/<int:student_id>/delete/', views.student_delete_api, name='student_delete_api'),
]
