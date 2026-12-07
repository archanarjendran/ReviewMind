
from django.urls import path
from . import views

urlpatterns = [
    path(
        'performance/',
        views.model_performance,
        name='model_performance'
    ),
]
