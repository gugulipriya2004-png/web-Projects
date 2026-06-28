from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login as auth_login,logout as auth_logout,authenticate
from django.contrib.auth.decorators import login_required
from base.models import CartModel
# Create your views here.
def login(request):
    if request.method=='POST':
        print(request.POST)
        print('username')
        username=request.POST.get('username')
        password=request.POST.get('password')
        print(username,password)
        user=authenticate(username=username,password=password)
        print(user)
        if user is not None:
            print('yes')
            auth_login(request,user)
            return redirect('home')
        else:
            return render (request,'login.html',{'error':'invalid username and password'})

    return render(request,'login.html')

def register(request):


    if request.method=='POST':
        try:
            User.objects.get(username=request.POST['username'])
            return render(request,'register.html',{'error':'username already exists'})
        except:
            first_name=request.POST['first_name']
            last_name=request.POST['last_name']
            username=request.POST['username']
            email=request.POST['email']
            u=User.objects.create(first_name=first_name,last_name=last_name,username=username,email=email)
            u.set_password(request.POST['password'])
            u.save()
            return redirect('login')
    return render(request,'register.html')

def profile(request):
    cartp_count=CartModel.objects.filter(host=request.user).count()
    print(cartp_count)
    return render(request,'profile.html',{'cartp_count':cartp_count,'data':request.user})
def logout(request):
    auth_logout(request)
    return redirect('login')
@login_required(login_url=login)
def update(request):
    data=request.user
    if request.method=='POST':
        fname=request.POST['First_name']
        lname=request.POST['Last_name']
        email=request.POST['email']
        data.first_name=fname
        data.last_name=lname
        data.email=email
        data.save()
        return redirect('profile')
    return render(request,'update.html')
'''
1.register
2.login
3.profile
4.logout
5.reset password
6.forgot password
'''