from django.shortcuts import render

# Create your views here.


def home_view3(request):
    return render(request, 'home3.html')

def about_view3(request):
    return render(request, 'about3.html')

def contact_view3(request):
    return render(request, 'contact3.html')