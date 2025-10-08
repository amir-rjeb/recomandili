from django.shortcuts import render, redirect
from django.utils.http import url_has_allowed_host_and_scheme
from django.contrib.auth import login as auth_login
from django.contrib import messages
from django.contrib.auth.views import LoginView, LogoutView
from .forms import RegisterForm, CustomAuthenticationForm
from .forms import OnboardingForm
from django.contrib.auth.decorators import login_required
from .models import Onboarding


def home(request):
    return render(request, 'accounts/home.html')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, 'Compte créé avec succès. Bienvenue !')
            # Respect a safe `next` parameter if provided (GET or POST).
            next_url = request.POST.get('next') or request.GET.get('next')
            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                return redirect(next_url)
            try:
                _ = user.onboarding
                return redirect('home')
            except Exception:
                return redirect('onboarding')
        else:
            messages.error(request, 'Erreur lors de la création du compte. Vérifiez les champs.')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    authentication_form = CustomAuthenticationForm

    def form_valid(self, form):
        # Called when form is valid and user is authenticated
        messages.success(self.request, f"Bienvenue {form.get_user().username} !")
        # decide redirect: if user has no onboarding -> go there, else home
        user = form.get_user()
        try:
            _ = user.onboarding
            return super().form_valid(form)
        except Exception:
            # redirect to onboarding
            from django.shortcuts import redirect
            response = redirect('onboarding')
            return response

    def form_invalid(self, form):
        # Called when form has errors (invalid credentials)
        messages.error(self.request, 'Échec de la connexion. Vérifiez vos identifiants.')
        return super().form_invalid(form)


class CustomLogoutView(LogoutView):
    next_page = 'login'

    def dispatch(self, request, *args, **kwargs):
        messages.info(request, 'Vous avez été déconnecté.')
        return super().dispatch(request, *args, **kwargs)


@login_required
def onboarding(request):
    try:
        obj = request.user.onboarding
    except Onboarding.DoesNotExist:
        obj = None
    if request.method == 'POST':
        form = OnboardingForm(request.POST, instance=obj)
        if form.is_valid():
            ob = form.save(commit=False)
            ob.user = request.user
            ob.save()
            return redirect('home')
    else:
        form = OnboardingForm(instance=obj)
    return render(request, 'accounts/onboarding.html', {'form': form})
