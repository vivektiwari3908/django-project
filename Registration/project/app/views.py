from django.shortcuts import render
from .models import Student
# Create your views here.
def landing(req):
    return render(req,'landing.html')

def register(req):
    return render(req,'register.html')

def registerdata(req):
    n = req.POST.get('Name')
    e = req.POST.get('Email')
    c = req.POST.get('Contact')
    d = req.POST.get('Details')
    Student.objects.create(Name=n,Email=e,Contact=c,Details=d)


def stu_data(req):
    data = Student.objects.all()
    print(data)
    return render(req,'data.html',{'key':data})



