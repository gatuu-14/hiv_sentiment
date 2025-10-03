from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("dataset/", views.dataset, name="dataset"),
    path("records/", views.records, name="records"),
    path("feedback/", views.feedback, name="feedback"),
    path("about/", views.about, name="about"),
    path("charts/", views.charts, name="charts"),  # Matplotlib dashboard
    
]

