from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.student_list, name='student-list'),
    path('students/add/', views.add_student, name='add-student'),
    path('students/update/<int:pk>', views.update_student, name='update-student'),
    path('students/delete/<int:pk>', views.delete_student, name='delete-student'),
]
