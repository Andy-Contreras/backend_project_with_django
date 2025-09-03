from rest_framework import permissions

class TaskPermission(permissions.BasePermission):
    """
    Permiso por rol:
        admin : Todo
        member : puede CRUD solo sus tareas(no borrar datos)
        viewer : solo leer
    
    """
    
    def has_permission(self, request, view):
        # Todos deben estar autenticados
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.role == 'admin':
            return True
        
        if user.role == 'member':
            if view.action == 'destroy':
                return False # no puede borrar
            # solo puede moficiar sus porpias tareas
            if view.action in ['update','partial_update']:
                return obj.owner == user
            return True
        
        if user.role == 'viewer':
            # solo puede leer
            return view.action in ['retrieve', 'list']
        return False
        
        