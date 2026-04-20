from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # Role choices as per the project requirement
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('manager', 'Manager'),
        ('staff', 'Front-desk Staff'),
        ('student', 'Student'),
    )
    
    # Adding the role field to the custom user model
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    
    # You can add phone number or other common fields here if needed
    phone_number = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.role})"