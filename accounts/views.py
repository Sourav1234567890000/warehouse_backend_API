from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .permissions import IsAdmin


# Create your views here.
class AdminOnlyView(APIView):
    
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        return Response({
            "success" : True,
            "message" : "Welcome Admin"
        })