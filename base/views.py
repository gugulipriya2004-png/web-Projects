from django.shortcuts import render,redirect
from .models import *
from django.db.models import Q
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request):
    print(request.GET)
    if request.user.is_authenticated:
        cartp_count=CartModel.objects.filter(host=request.user).count()
    else:
        cartp_count=False
    no_match=False
    trending=False
    offer=False
    if 'search' in request.GET:
        search=request.GET['search']
        print(search)
        data=Product.objects.filter(Q(pname__icontains=search) | Q(pdesc__icontains=search) | Q(pcatagory__icontains=search))
        if len(data)==0:
            no_match=True
    elif 'catagory' in request.GET:
        catagory=request.GET['catagory']
        data=Product.objects.filter(pcatagory=catagory)
    elif 'Trending' in request.GET:
        data=Product.objects.filter(trending=True)
        trending=True
        print(data)
    elif 'offer' in request.GET:
        data=Product.objects.filter(offer=True) 
        offer=True
        print(data)
    else:
        data=Product.objects.all()
    
    a=Product.objects.all()
    catagory=[]
    for i in a:
        if i.pcatagory not in catagory:
            catagory+=[i.pcatagory]
    print(catagory)
    return render(request,'home.html',{'data':data,'no_match':no_match,'catagory':catagory,'search_bar':True,'trending':trending,'offer':offer,'cartp_count':cartp_count})
login_required(login_url='login')
def cart(request):
    cartp_count=CartModel.objects.filter(host=request.user).count()
    print(cartp_count)
    totalprice=0
    cartp=CartModel.objects.filter(host=request.user)
    for i in cartp:
        totalprice+=i.totalprice
    print(totalprice)
    return render(request,'cart.html',{'cartp':cartp,'totalprice':totalprice,'cartp_count':cartp_count})
@login_required(login_url='login')
def addtocart(request,id):
    if not request.user.is_authenticated:
        return render ('cart.html',{'msg':True})
    product=Product.objects.get(id=id)
    try:
        cp=CartModel.objects.get(pname=product.pname,host=request.user)
        cp.quantity+=1
        cp.totalprice+=product.price
        cp.save()
    except:
        CartModel.objects.create(
            pname=product.pname,
            price=product.price,
            pcategory=product.pcatagory,
            quantity=1,
            totalprice=product.price,
            host=request.user
        )
        print('add to cart')
    return redirect('cart')
def remove(request,id):
    a=CartModel.objects.get(id=id)
    a.delete()
    return redirect ('cart')
def increment(request,id):
    b=CartModel.objects.get(id=id)
    b.quantity+=1
    b.totalprice+=b.price
    b.save()
    return redirect('cart')
def decrement(request,id):
    c=CartModel.objects.get(id=id)
    if c.quantity >1:
        c.quantity-=1
        c.totalprice-=c.price
        c.save()
    else:
        c.delete()
    return redirect ('cart')
