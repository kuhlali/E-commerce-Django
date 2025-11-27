from django.shortcuts import render, redirect
from .models import Contact

# Create your views here.
def home(request):
    return render(request,template_name='index.html')
def single(request):
    return render(request,template_name='single.html')
def bestseller(request):
    return render(request,template_name='bestseller.html')
def cart(request):
    return render(request,template_name='cart.html')
def cheackout(request):
    return render(request,template_name='cheackout.html')
def contact(request):
    if request.method == 'POST':
        name=request.POST['name']
        email=request.POST['email']
        subject=request.POST['subject']
        message=request.POST['message']
        project=request.POST['project']
        phone=request.POST['phone']

        query=Contact(name=name,email=email,subject=subject,message=message,phone=phone,project=project)
        query.save()
        return redirect("/")
    return render(request,template_name='contact.html')
def shop(request):
    return render(request,template_name='shop.html')
