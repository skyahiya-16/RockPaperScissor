from django.urls import path

from .views import *

urlpatterns = [
    path("",game,name="game"),
    path("restart",restart,name="restart")
]
