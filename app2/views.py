from django.shortcuts import render

# Create your views here.

def home_view2(request):
    return render(request, 'home2.html')

def about_view2(request):
    return render(request, 'about2.html')

def contact_view2(request):
    return render(request, 'contact2.html')