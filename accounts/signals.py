       
from django.db.models.signals import post_save
from django.contrib.auth.models import User, Group  # ← Group را هم import کن!
from .models import Customer

def customer_profile(sender, instance, created, **kwargs):  # ✅ instance و created
    if created:  # ✅ created (با d)
        group, created_group = Group.objects.get_or_create(name='customer')  # ✅ ایمن‌تر
        instance.groups.add(group)  # ✅ instance (با e)
        
        Customer.objects.create(
            user=instance,  # ✅ instance (با e)
            name=instance.username,
        )

post_save.connect(customer_profile, sender=User)


       