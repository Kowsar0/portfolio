from django.shortcuts import render
from .models import Project

def home(request):
    return render(request, 'home.html')

def projects(request):
    return render(request, 'projects.html')

def contact(request):
    return render(request, 'contact.html')

def projects(request):
    all_projects = Project.objects.all().order_by('-created_at')
    return render(request, 'projects.html', {'projects': all_projects})