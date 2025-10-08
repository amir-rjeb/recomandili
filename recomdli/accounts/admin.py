from django.contrib import admin
from .models import Profile
from .models import Onboarding


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'address', 'phone')
    search_fields = ('user__username', 'user__email', 'phone')


@admin.register(Onboarding)
class OnboardingAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'created_at')
    list_filter = ('role',)
    search_fields = ('user__username', 'purpose')
