from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .permissions import IsAdmin,IsAuditor
from .permissions import IsAdminOrAuditor, IsAdminOrTechnician,IsTechnician
from .serializers import CreateUserSerializer, UserListSerializer, UpdateUserSerializer,ResetPasswordSerializer
from .models import WarehouseUser


# Create your views here.
class AdminOnlyView(APIView):
    
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        return Response({
            "success" : True,
            "message" : "Welcome Admin"
        })

class AuditorOnlyView(APIView):
    
    permission_classes = [IsAuthenticated, IsAuditor]
    
    def get(self, request):
        return Response({
            "success" : True,
            "message" : "Welcome Auditor"
        })

class TechnicianOnlyView(APIView):
    
    permission_classes = [IsAuthenticated, IsTechnician]
    
    def get(self, request):
        return Response({
           "success" : True,
            "message" : "Welcome Technician" 
        })
        
class AdminOrAuditorView(APIView):

    permission_classes = [IsAuthenticated, IsAdminOrAuditor]

    def get(self, request):
        return Response({
            "success": True,
            "message": "Welcome Admin or Auditor"
        })
        
class  AdminOrTechnicianView(APIView):
    
    permission_classes = [IsAuthenticated, IsAdminOrTechnician]
    
    def get(self,request):
       return Response({
            "success": True,
            "message": "Welcome Admin or Technician"
        }) 
    
class AdminUserCreateView(APIView):

    permission_classes = [IsAuthenticated, IsAdmin]

    def post(self, request):

        serializer = CreateUserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.save()

        return Response({
            "success": True,
            "message": "User created successfully.",
            "user": CreateUserSerializer(user).data
        }, status=201)
    def get(self, request):
        users = WarehouseUser.objects.all().order_by("-date_joined")

        serializer = UserListSerializer(users, many=True)

        return Response({
            "success": True,
            "users": serializer.data
        })
class UpdateUserView(APIView):

    permission_classes = [IsAuthenticated, IsAdmin]

    def patch(self, request, user_id):

        user = WarehouseUser.objects.filter(id=user_id).first()

        if user is None:
            return Response({
                "success": False,
                "message": "User not found."
            }, status=404)

        serializer = UpdateUserSerializer(
            user,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "success": True,
            "message": "User updated successfully."
        })
class DeactivateUserView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def patch(self, request, user_id):

        user = WarehouseUser.objects.filter(id=user_id).first()

        if user is None:
            return Response({
                "success": False,
                "message": "User not found."
            }, status=404)

        if user.id == request.user.id:
            return Response({
                "success": False,
                "message": "You cannot deactivate your own account."
            }, status=400)

        user.is_active = False
        user.save(update_fields=["is_active"])

        return Response({
            "success": True,
            "message": "User access removed successfully."
        })
class ResetPasswordView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def patch(self, request, user_id):

            user = WarehouseUser.objects.filter(id=user_id).first()

            if user is None:
                return Response({
                    "success": False,
                    "message": "User not found."
                }, status=404)

            serializer = ResetPasswordSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            user.set_password(serializer.validated_data["password"])
            user.save(update_fields=["password"])

            return Response({
                "success": True,
                "message": "Password reset successfully."
            })


class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        return Response({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role,
            "is_active": user.is_active,
        })