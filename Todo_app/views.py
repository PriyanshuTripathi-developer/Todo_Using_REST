from django.shortcuts import render
from rest_framework import viewsets
from .serializers import TaskSerializer
from .models import Task
from rest_framework.response import Response

def index(request):
    return render(request, "index.html")

class TaskViewSet(viewsets.ModelViewSet):
    queryset =  Task.objects.all()
    serializer_class = TaskSerializer