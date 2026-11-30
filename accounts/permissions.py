from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    
    def has_permission(self, request, view):
        return(
            request.user.is_authenticated
            and request.user.role == "ADMIN"
        )

class IsAuditor(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == "AUDITOR"
        )

class IsTechnician(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated #Authentication: Is the user logged in?
            and request.user.role == "TECHNICIAN" # Authorization: Does the user have the required role?
        )
        
class IsAdminOrAuditor(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role in ["ADMIN", "AUDITOR"]
        )

class IsAdminOrTechnician(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role in ["ADMIN", "TECHNICIAN"]
        )