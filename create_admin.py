
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
import os

class Command(BaseCommand):
    help = 'Create or update default admin user using environment variables or defaults.'

    def handle(self, *args, **kwargs):
        email = os.getenv('ADMIN_EMAIL', 'gokulvijayakumar76@gmail.com')
        username = os.getenv('ADMIN_NAME', 'Gokul')
        password = os.getenv('ADMIN_PASSWORD', 'gokul7604')
        user, created = User.objects.get_or_create(email=email, defaults={'username': username})
        if created:
            user.is_staff = True
            user.is_superuser = True
            user.set_password(password)
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Created admin {email}'))
        else:
            # ensure admin flags and password are set
            user.is_staff = True
            user.is_superuser = True
            user.set_password(password)
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Updated admin {email}'))
