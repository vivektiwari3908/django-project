from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse

# Create your views here.
# def home(req):
#     return HttpResponse("Hello......")

# def home(req):
#     return HttpResponse("<h1>Hello......</h1>")

def myjsonresponse(req):
    # data = "Python+Django"
    # data = 10
    # data = [1,2,3,4,5]
    # data = (1,2,3,4,5)
    data = {'name':"Neeraj",'age':37}
    return JsonResponse(data)


def myrender(req):
    # return render(req,'myrender.html')
    data = {'name':"Neeraj",'age':37}
    return render(req,'myrender.html',data)


from django.urls import reverse
from urllib.parse import urlencode
def myredirect(req):
    # return redirect('home')
    base_url = reverse('home')
    data = urlencode({'name':"Neeraj",'email':"neeraj@gmail.com"})
    url=f'{base_url}?{data}'
    return redirect(url)

def home(req):
    return render(req,'home.html')

def about(req):
    return render(req,'about.html')

def register(req):
    return render(req,'register.html')

def login(req):
    return render(req,'login.html')

def contact(req):
    return render(req,'contact.html')
    
def base(req):
    return render(req,'base.html')
