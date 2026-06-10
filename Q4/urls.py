from django.urls import path
from .views import rectangle_view

urlpatterns = [
    path('', rectangle_view, name='Q4'),
]