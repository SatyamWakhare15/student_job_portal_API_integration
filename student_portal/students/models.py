from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractBaseUser,BaseUserManager

class StudentManager(BaseUserManager):
    def create_user(self, full_name, email, mobile_number, password=None):
        if not email:
            raise ValueError("Email is required for login")
        user = self.model(
            full_name=full_name,
            email=self.normalize_email(email),
            mobile_number=mobile_number
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    
class Student(AbstractBaseUser):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=15,unique=True)
    is_active = models.BooleanField(default= True)

    objects = StudentManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['mobile_number']

    def __str__(self):
        return self.email
    
class Job(models.Model):
    job_title = models.CharField(max_length=100)
    company_name = models.CharField(max_length=100)
    job_description = models.TextField()
    def __str__(self):
        return self.job_title
        
        
