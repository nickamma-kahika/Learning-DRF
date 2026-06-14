from .views import SectionListCreateAPI, SectionRetrieveUpdateDeleteAPI
from django.urls import path as url

urlpatterns = [
    url('sections/', SectionListCreateAPI.as_view()),
    url('sections/<int:pk>', SectionRetrieveUpdateDeleteAPI.as_view()),
]