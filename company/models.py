from django.db import models
from.models import*
# Create your models here.

class Company(models.Model):
    company_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    website = models.URLField(blank=True,null=True)
    address = models.TextField()
    description = models.TextField()
    password = models.CharField(max_length=128)
    status = models.CharField(max_length=20,default='pending')
    date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.company_name

class Internship(models.Model):

    MODE_CHOICES = [
        ('Remote', 'Remote'),
        ('Offline', 'Offline'),
        ('Hybrid', 'Hybrid'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='internships'
    )

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    description = models.TextField()
    skills = models.CharField(max_length=300)
    duration = models.CharField(max_length=100)
    stipend = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )
    location = models.CharField(max_length=200)

    mode = models.CharField(
        max_length=20,
        choices=MODE_CHOICES
    )

    vacancies = models.PositiveIntegerField()
    last_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    