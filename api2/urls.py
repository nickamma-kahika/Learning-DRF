from django.urls import path as url, include
from .views import TeacherAPI

urlpatterns = [
    url('teachers/', TeacherAPI.as_view()),
    url('teachers/<int:pk>', TeacherAPI.as_view()),
]


