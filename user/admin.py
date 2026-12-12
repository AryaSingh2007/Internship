from django.contrib import admin
from .models import *

# Register your models here.
class studentAdmin(admin.ModelAdmin):
    list_display=("id","name","email","password","phone","profile_photo","college","course","branch","skills","resume","created_at")
admin.site.register(student,studentAdmin)

class companyAdmin(admin.ModelAdmin):
    list_display=("id","company_name","email","password","logo","description","website","location","created_at")
    #added new catrgogy column
admin.site.register(company,companyAdmin)

class internshipAdmin(admin.ModelAdmin):
    list_display=("id","title","duration","location","stipend","work_mode","last_date","created_at","logo","category")
admin.site.register(internship,internshipAdmin)

class jobAdmin(admin.ModelAdmin):
    list_display=("id","company","company_name","job_title","description","location","required_skills","experience","salary","last_date","job_type","created_at","logo")
admin.site.register(job,jobAdmin)

class applicationAdmin(admin.ModelAdmin):
    list_display=("id","student","internship","job","resume","cover_letter","status","applied_date","interview_date")
admin.site.register(application,applicationAdmin)

class skillsAdmin(admin.ModelAdmin):
    list_display=("id","skills_name","category","description")
admin.site.register(skills,skillsAdmin)

class registrationAdmin(admin.ModelAdmin):
    list_display=("name","email","phone","password","profile_photo","address")
admin.site.register(registration,registrationAdmin)

class categoryAdmin(admin.ModelAdmin):
    list_display=("id","Category_name")
admin.site.register(category,categoryAdmin)

