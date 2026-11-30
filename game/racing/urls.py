from django.urls import path
from . import views

urlpatterns = [
    path("", views.racing_game, name="racing_game"),
]