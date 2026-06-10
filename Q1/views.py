# views.py
from django.http import HttpResponse
from django.contrib.auth.models import User
import time

def test_view(request):
    print("VIEW STARTED")

    username = f"testuser_{int(time.time())}"  # unique each time

    User.objects.create(username=username)

    print("VIEW FINISHED")

    return HttpResponse("Signal Test Completed")

