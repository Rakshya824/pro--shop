from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def loginUser(request):
    if request.method == 'POST':
        email = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = User.objects.get(email=email)
            user = authenticate(request, username=user.username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, 'Invalid Credentials')
        except User.DoesNotExist:
            messages.error(request, 'User does not exist')
            
    return render(request, 'login.html')

def logoutUser(request):
    logout(request)
    return redirect('home')

def registerUser(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        passwordConfirm = request.POST.get('passwordConfirm')

        if password != passwordConfirm:
            messages.error(request, 'Passwords do not match')
            return redirect('register')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'User with this email already exists')
            return redirect('register')

        user = User.objects.create_user(username=email, email=email, password=password, first_name=name)
        login(request, user)
        return redirect('home')

    return render(request, 'register.html')

@login_required
def getUserProfile(request):
    user = request.user
    orders = user.order_set.all()
    context = {'user': user, 'orders': orders}
    return render(request, 'profile.html', context)

@login_required
def updateUserProfile(request):
    pass

def getUsers(request):
    pass

def getUserById(request, pk):
    pass

def updateUser(request, pk):
    pass

def deleteUser(request, pk):
    pass
