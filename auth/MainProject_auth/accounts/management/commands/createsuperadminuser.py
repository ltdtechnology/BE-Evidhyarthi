from django.core.management.base import BaseCommand
from accounts.models import User

class Command(BaseCommand):
    help = 'Creates a SUPERADMIN user'

    def handle(self, *args, **kwargs):
        username = input("Username: ")
        email = input("Email: ")
        password = input("Password: ")

        if User.objects.filter(username=username).exists():
            print("User already exists.")
            return

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role="SUPERADMIN"
        )
        user.is_active = True
        user.save()
        print(f"Superadmin user '{username}' created successfully!")
