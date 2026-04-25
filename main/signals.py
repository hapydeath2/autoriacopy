from django.db.models.signals import post_migrate
from django.dispatch import receiver
from .models import User, UserProfile

@receiver(post_migrate)
def create_user_profiles(sender, **kwargs):
    if sender.name == 'main':
        try:
            for user in User.objects.filter(userprofile__isnull=True):
                UserProfile.objects.create(user=user)
        except Exception:
            pass
