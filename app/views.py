from django.shortcuts import render
from rest_framework.views import APIView
from .models import Student
from rest_framework.response import Response
from .serializers import StudentSerializer,RegisterSerializer
from rest_framework import status 
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import permissions

# Create your views here.
class student(APIView):
    permission_classes = [permissions.IsAuthenticated] #JWT_Authentication

    def get(self,request):
        item=Student.objects.all()
        serializer=StudentSerializer(item,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def post(self,request):
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class studentEdit(APIView):
    permission_classes = [permissions.IsAuthenticated] #JWT_Authentication

    
    def get(self,request,pk):
        item=get_object_or_404(Student,pk=pk)
        serializer=StudentSerializer(item)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def put(self,request,pk):
        item=get_object_or_404(Student,pk=pk)
        serializer=StudentSerializer(item,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,pk):
        item=get_object_or_404(Student,pk=pk)
        item.delete()
        return Response({"message": "Student deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

class RegisterView(APIView):
    
    def get(self,request):
        user=User.objects.all()
        serializer=RegisterSerializer(user,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def post(self,request):
        serializer=RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user=serializer.save()
            #JWT_Authentication
            refresh=RefreshToken.for_user(user)
            access=refresh.access_token
            return Response({'message':'user created succefully','data':serializer.data,'tokens':{
                'refresh': str(refresh),
                'access':str(access)
            }},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)