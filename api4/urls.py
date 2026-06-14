from django.urls import path
from . import views

urlpatterns = [
    path('public/', views.public_view, name='public-view'),
    path('private/', views.private_view, name='private-view'),
]