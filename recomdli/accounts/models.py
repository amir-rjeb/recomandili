from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    address = models.CharField(max_length=255, blank=True)
    phone = models.CharField(max_length=30, blank=True)

    def __str__(self):
        return f"Profile({self.user.username})"


class Onboarding(models.Model):
    ROLE_CHOICES = [
        ('student', 'Étudiant'),
        ('employee', 'Employé'),
        ('recruiter', 'RH'),
        ('other', 'Autre'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='onboarding')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='other')
    SECTOR_CHOICES = [
        ('tech', 'Tech'),
        ('marketing', 'Marketing'),
        ('finance', 'Finance'),
        ('rh', 'RH'),
        ('education', 'Éducation'),
        ('other', 'Autres'),
    ]
    sector = models.CharField(max_length=30, choices=SECTOR_CHOICES, default='other')
    SOURCE_CHOICES = [
        ('facebook','Facebook'),
        ('instagram','Instagram'),
        ('linkedin','LinkedIn'),
        ('youtube','YouTube'),
        ('other','Autres'),
    ]
    source = models.CharField(max_length=30, choices=SOURCE_CHOICES, default='other')
    purpose = models.CharField(max_length=255, blank=True, help_text='Pourquoi utilisez-vous la plateforme ?')
    subscribe_news = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Onboarding({self.user.username})"
