from django.db.models.signals import post_save
from django.dispatch import receiver
from.models import User



import time

# Q1.
@receiver(post_save, sender=User)
def test_signal(sender, instance, created, **kwargs):
    print("Signal Started")
    time.sleep(5)
    print("Signal finished")









