from django.shortcuts import render

def home(request):
    return render(request, 'base.html')

def production(request):
    return render(request, 'production.html')

def innovation(request):
    return render(request, 'innovation.html')

def projects(request):
    return render(request, 'projects.html')

def research(request):
    return render(request, 'research.html')
