from rest_framework import serializers
from .models import Student,Job

class StudentSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = Student
        fields = ['full_name','email','mobile_number','password']
        
    def create(self,validated_data):
        return Student.objects.create_user(
            full_name=validated_data['full_name'],
            email=validated_data['email'],
            mobile_number=validated_data['mobile_number'],
            password=validated_data['password']
        )
class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = '__all__'