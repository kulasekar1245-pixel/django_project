from django.contrib import admin
from .models import Students,StudentProfile

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display=('student','address')

@admin.register(Students)
class StudentAdmin(admin.ModelAdmin):
    list_display=('name','age','email','course')
    search_fields=('name','email')
    list_filter=('course',)

# Register your models here.
