from django.shortcuts import render
from .models import tasks
from .serializers import TaskSerializer
from rest_framework import viewsets, permissions, filters
from .permissions import TaskPermission
from django_filters.rest_framework import DjangoFilterBackend
# Create your views here.

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    queryset = tasks.objects.all()
    permission_classes = [TaskPermission]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['owner', 'created_at'] # filtros exactos
    search_fields = ['title', 'description'] # busqueda parcial
    ordering_fields = ['created_at', 'title'] # ordenamiento 
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
        
    
    
    
    # def get_permissions(self):
    #     if self.request.user.role == 'admin':
    #         return [permissions.IsAuthenticated()]
    #     elif self.request.user.role == 'member':
    #         if self.action in ['list', 'retrieve', 'create', 'update', 'partial_update']:
    #             return [permissions.IsAuthenticated()]
    #         return [permissions.IsAdminUser()]  # no puede borrar
    #     else:  # viewer
    #         if self.action in ['list', 'retrieve']:
    #             return [permissions.IsAuthenticated()]
    #         return [permissions.IsAdminUser()]