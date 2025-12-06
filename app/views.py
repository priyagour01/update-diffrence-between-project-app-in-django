from django.shortcuts import render

# Create your views here.
def home(req):
    return render(req, 'home.html', {'msg': 'Hello Django! My Name Is Priya Gour!'})
