from django.db import models
from .models import *

# Create your models here.
class student(models.Model):
    name=models.CharField(max_length=30,null=True)
    email=models.CharField(max_length=30,null=True)
    password=models.CharField(max_length=30,null=True)
    phone=models.CharField(max_length=30,null=True)
    profile_photo=models.ImageField(upload_to="profile/",null=True)
    college=models.CharField(max_length=30,null=True)
    course=models.CharField(max_length=30,null=True)
    branch=models.CharField(max_length=30,null=True)
    skills=models.CharField(max_length=30,null=True)
    resume=models.FileField(upload_to="resume/",null=True)
    created_at=models.DateTimeField(auto_now_add=True,null=True)


class company(models.Model):
    company_name=models.CharField(max_length=50,null=True)    
    email=models.CharField(max_length=50,null=True)    
    password=models.CharField(max_length=50,null=True)    
    logo=models.ImageField(upload_to="static/profile/",null=True)    
    description=models.CharField(max_length=50,null=True)    
    website=models.CharField(max_length=50,null=True)    
    location=models.CharField(max_length=50,null=True)    
    created_at=models.DateTimeField(auto_now_add=True,null=True)   


class internship(models.Model):
   
    title=models.CharField(max_length=50,null=True,blank=True)    
    skills_required=models.CharField(max_length=50,null=True)    
    location=models.CharField(max_length=50,null=True)    
    duration=models.CharField(max_length=50,null=True)    
    stipend=models.CharField(max_length=50,null=True)    
    work_mode=models.CharField(max_length=50,null=True)    
    last_date=models.DateField(blank=True,null=True)    
    created_at=models.DateTimeField(auto_now_add=True,null=True) 
    logo=models.ImageField(upload_to="static/profile/",null=True)  
    category=models.ForeignKey('category',on_delete=models.CASCADE,null=True,blank=True)
    def __str__(self):
         return self.title
       
     


class job(models.Model):
    company=models.ForeignKey(company,on_delete=models.CASCADE)  
    company_name=models.CharField(max_length=50,null=True)    
    job_title=models.CharField(max_length=50,null=True)    
    description=models.CharField(max_length=50,null=True)    
    required_skills=models.CharField(max_length=50,null=True)    
    qualification=models.CharField(max_length=50,null=True)    
    experience=models.CharField(max_length=50,null=True)    
    salary=models.CharField(max_length=50,null=True)    
    location=models.CharField(max_length=50,null=True)        
    job_type=models.CharField(max_length=50,null=True)        
    last_date=models.DateField(blank=True,null=True)        
    created_at=models.DateTimeField(auto_now_add=True,null=True)  
    logo=models.ImageField(upload_to="static/profile/",null=True)   

class application(models.Model):
    student=models.ForeignKey(student,on_delete=models.CASCADE)     
    internship=models.ForeignKey(internship,on_delete=models.CASCADE,null=True,blank=True)    
    job=models.ForeignKey(job,on_delete=models.CASCADE,null=True,blank=True)    
    resume=models.CharField(max_length=50,null=True)    
    cover_letter=models.CharField(max_length=50,null=True)    
    status=models.CharField(max_length=50,null=True)    
    applied_date=models.DateField(blank=True,null=True)    
    interview_date=models.DateField(blank=True,null=True)    


class skills(models.Model):
    skills_name=models.CharField(max_length=50,null=True)    
    category=models.CharField(max_length=50,null=True)    
    description=models.CharField(max_length=50,null=True)    

class registration(models.Model):
    name=models.CharField(max_length=50,null=True)
    email=models.EmailField(primary_key=True)    
    phone=models.CharField(max_length=30,null=True)
    password=models.CharField(max_length=30,null=True)
    profile_photo=models.ImageField(upload_to="static/profile/",null=True)
    address=models.TextField(null=True)  

class intern_data(models.Model):
        name=models.CharField(max_length=50,null=True)
        email=models.EmailField(primary_key=True)    
        phone=models.CharField(max_length=30,null=True)
        profile_photo=models.ImageField(upload_to="static/profile/",null=True)
        address=models.TextField(null=True)  
        skills=models.CharField(max_length=50,null=True)    
        course=models.CharField(max_length=50,null=True)    
        state=models.CharField(max_length=50,null=True)    
        year=models.CharField(max_length=50,null=True) 
        applied_date=models.DateField(blank=True,null=True)
        resume=models.CharField(max_length=50,null=True)       
        birth=models.CharField(max_length=50,null=True)       
        gender=models.CharField(max_length=50,null=True)       
        college=models.CharField(max_length=100,null=True) 

class category(models.Model):
     Category_name=models.CharField(max_length=50,null=True)
def __str__(self):
         return self.Category_name
