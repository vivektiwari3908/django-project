from django.shortcuts import render
from .models import Student

# Create your views here.
def landing(req):
    return render(req,'landing.html')

def register(req):
    return render(req,'register.html')

def registerdata(req):
   def registerdata(req):
    n = req.POST.get('Name')
    e = req.POST.get('Email')
    c = req.POST.get('Contact')
    d = req.POST.get('Details')
    user=Student.objects.filter(Email=e)

    if user:
        msg="Email already exist"
        return render(req,'register.html',{'msg':msg})
    else:
        Student.objects.create(Name=n,Email=e,Contact=c,Details=d)

