from django.shortcuts import render, HttpResponse

# Create your views here.


def home_view(request):
    return render(request, 'home1.html')

def about_view(request):
    return render(request, 'about1.html')

def contact_view(request):
    return render(request, 'contact1.html')