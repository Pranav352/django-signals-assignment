from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Product

@receiver(post_save, sender=Product)
def product_post_save(sender, instance, created, **kwargs):
    print("Signal Executed")

    # Force an error
    raise Exception("Signal Failed")





