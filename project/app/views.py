from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def index(request):
    return render(request, 'index.html')

def appointment(request):
    if request.method == 'POST':
        # Process the appointment form data here
        # For example, you can extract data from request.POST and save it to the database
        return render(request, 'succes.html')  
    else:
        return render(request, 'booking.html')

def success(request):
    return render(request, 'succes.html')

def login(request):
    if request.method == 'POST':
        # Process login form data here
        return render(request, 'profile.html')
    return render(request, 'login.html')

def register(request):
    if request.method == 'POST':
        # Process registration form data here
        return render(request, 'index.html')
    return render(request, 'register.html')

def profile(request):
    # Fetch user profile data here
    if request.method == 'POST':
        # Process profile update form data here
        return render(request, 'profile.html')
    return render(request, 'profile.html')

def logout(request):
    # Handle user logout here
    return render(request, 'index.html')    

def contact(request):
    return render(request, 'contact.html')  

def about(request):
    return render(request, 'about.html')    