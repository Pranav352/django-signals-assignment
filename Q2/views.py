import threading
from .models import TestModel
from django.http import HttpResponse
import time

def test_view(request):
    print("VIEW THREAD:", threading.current_thread().name)
    print("View Thread ID:", threading.get_ident())
    
    username = f"test_{int(time.time())}"
    # Trigger signal
    TestModel.objects.create(name=username)

    return HttpResponse("Signal Test")