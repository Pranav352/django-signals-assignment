from django.db.models.signals import post_save
from django.dispatch import receiver
from.models import TestModel



import threading
@receiver(post_save, sender=TestModel)
def user_save_signal(sender,instance, **kwargs):
    
    print("Signal thread:",threading.current_thread().name)
    print("Signal Thread ID:", threading.get_ident())
    







