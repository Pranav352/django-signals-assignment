from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from .rectangle import Rectangle


def rectangle_view(request):
    rectangle = Rectangle(10, 5)

    output = []

    for item in rectangle:
        output.append(str(item))

    return HttpResponse("<br>".join(output))