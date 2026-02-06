from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .models import Job
from .serializers import JobSerializer, StudentSerializer

class RegisterAPI(APIView):
    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Student registered successfully"})
        return Response(serializer.errors, status=400)

class LoginAPI(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        user = authenticate(email=email, password=password)
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({"refresh": str(refresh), "access": str(refresh.access_token)})
        return Response({"error": "Invalid Credentials"}, status=401)

class JobListAPI(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        jobs = Job.objects.all()
        serializer = JobSerializer(jobs, many=True)
        return Response(serializer.data)

def home(request):
    from django.http import HttpResponse
    return HttpResponse("<h1>Welcome to the Student Portal API</h1><p>Available endpoints:</p><ul><li>/register/</li><li>/login/</li><li>/jobs/</li><li>/admin/</li></ul>")


                

        



        
# Create your views here.
