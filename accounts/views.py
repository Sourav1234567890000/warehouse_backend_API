from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .permissions import IsAdmin
from .permissions import IsAuditor
from .permissions import IsTechnician
from .permissions import IsAdminOrAuditor, IsAdminOrTechnician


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
    
     