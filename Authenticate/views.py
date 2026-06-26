from django.shortcuts import  *
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth import login
from django.db import transaction
from .forms import UserRegistrationForm , ProfileRegistrationForm
# Create your views here.
@transaction.atomic
def register_view(request):
    if request.method=="POST":
        user_form=UserRegistrationForm(request.POST)
        profile_form=ProfileRegistrationForm(request.POST)

        if user_form.is_valid() and profile_form.is_valid():
            user=user_form.save()

            profile=profile_form.save(commit=False)
            profile.user=user
            profile.save()

            login(request,user)
            return redirect("login")
    else:
        user_form=UserRegistrationForm()
        profile_form=ProfileRegistrationForm()
    context={
        'user_f':user_form,
        'profile_f':profile_form
    }
    return render(request,"Register.html",context)
@login_required
def Home(request):
    return HttpResponse("This is the dashboard")
def Login(request):
    if request.method=="POST":
        form=AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            messages.success(request,f"Welcome back, {user.username}")
            return redirect("home")
        else:
            messages.error(request,"Invalid username or Password")
    else:
        form=AuthenticationForm()
    return render(request,"login.html",{'form':form})