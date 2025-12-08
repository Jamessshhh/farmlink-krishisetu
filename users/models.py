from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    USER_TYPES = [
        ('FARMER', 'Farmer'),
        ('OWNER', 'Equipment Owner'),
        ('BOTH', 'Both'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # --- NEW FIELDS ---
    farm_name = models.CharField(max_length=100, blank=True, help_text="e.g. Green Valley Farms")
    user_type = models.CharField(max_length=10, choices=USER_TYPES, default='FARMER')
    phone_number = models.CharField(max_length=15, blank=True)
    address = models.TextField(max_length=500, blank=True)
    district = models.CharField(max_length=100, blank=True)
    image = models.ImageField(default='default.jpg', upload_to='profile_pics')

    def __str__(self):
        return f'{self.user.username} Profile'

# Auto-create profile when user signs up
@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_profile(sender, instance, **kwargs):
    instance.profile.save()