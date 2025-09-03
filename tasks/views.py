from django.shortcuts import render
from .models import tasks
from .serializers import TaskSerializer
from rest_framework import viewsets, permissions
# Create your views here.

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    queryset = tasks.objects.all()
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    
    def get_permissions(self):
        if self.request.user.role == 'admin':
            return [permissions.IsAuthenticated()]
        elif self.request.user.role == 'member':
            if self.action in ['list', 'retrieve', 'create', 'update', 'partial_update']:
                return [permissions.IsAuthenticated()]
            return [permissions.IsAdminUser()]  # no puede borrar
        else:  # viewer
            if self.action in ['list', 'retrieve']:
                return [permissions.IsAuthenticated()]
            return [permissions.IsAdminUser()]