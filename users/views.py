from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # Replace with your home page URL name
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'users/login.html')
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Auto-login after registration (optional)
            return redirect('home')  # updated
  # or whatever name you used for your main news page
 # Replace 'home' with your news page name
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})


# Create your views here.
