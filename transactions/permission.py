from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.groups.filter(name='Admin').exists()

class IsAnalyst(BasePermission):
    def has_permission(self, request, view):
        return request.user.groups.filter(name='Analyst').exists()

class IsViewer(BasePermission):
    def has_permission(self, request, view):
        return request.user.groups.filter(name='Viewer').exists()

class IsAdminOrAnalystOrViewer(BasePermission):
    def has_permission(self, request, view):
        return request.user.groups.filter(name__in=['Admin', 'Analyst', 'Viewer']).exists()