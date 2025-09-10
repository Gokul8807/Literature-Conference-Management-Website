
from allauth.account.signals import user_logged_in, user_signed_up
from django.dispatch import receiver
from .models import LoginLog, UserProfile
from django.contrib.auth.models import User

@receiver(user_logged_in)
def create_login_log(request, user, **kwargs):
    ip = request.META.get('REMOTE_ADDR') or request.META.get('HTTP_X_FORWARDED_FOR')
    if ip and ',' in ip:
        ip = ip.split(',')[0].strip()
    LoginLog.objects.create(user=user, ip_address=ip)

@receiver(user_signed_up)
def create_user_profile(request, user, **kwargs):
    UserProfile.objects.get_or_create(user=user)
