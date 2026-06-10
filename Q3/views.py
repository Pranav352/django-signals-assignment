
from django.http import HttpResponse
from django.db import transaction
from .models import Product

# Create your views here.
def test_view_Q3(request):
        try:
         with transaction.atomic():
            Product.objects.create(name="Laptop")
            print("Product Created")

        except Exception as e:
            print("Exception:", e)

        count = Product.objects.filter(name="Laptop").count()
        return HttpResponse(f"Products in DB: {count}")
