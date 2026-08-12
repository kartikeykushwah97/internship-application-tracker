from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterForm, LoginForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def register(request):
    
    if request.method == "POST":
        
        form = RegisterForm(request.POST)
        
        if form.is_valid():
            
            form.save()
            
            messages.success(
                request,
                "Account created successfully! Please log in."
            )
            
            return redirect("login")
        else:
            print(form.errors)
        
    else:
        
        form = RegisterForm()
        
    context = {
        "form":form
        }
        
    return render(request, "accounts/register.html", context)
    
    
    
def login_view(request):
    
    if request.method == "POST":
        
        form = LoginForm(request, data=request.POST)
        
        if form.is_valid():
            
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            
            user = authenticate(
                request,
                username=username,
                password=password,
            )
            
            if user is not None:
                
                login(request, user)
                messages.success(
                    request,
                    f"Welcome back, {request.user.username}!"
                )
                
                return redirect("application_list")
            
    else:
        form = LoginForm(request)
        
    context = {
        "form": form,
    }
    
    return render(request, "accounts/login.html", context)


@login_required
def logout_view(request):
    
    logout(request)
    messages.success(
        request,
        "You have been logged out successfully."
    )
    
    
    return redirect("login")
