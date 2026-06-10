from django.urls import path
from .views import test_view_Q3

urlpatterns = [
    path('', test_view_Q3, name='q3'),
]