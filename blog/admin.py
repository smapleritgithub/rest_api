from django.contrib import admin
from .models import Student,Employee,Blog,Comment
# Register your models here.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display=['student_id','name','branch']
    
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display=['emp_id','emp_name','designation']
    
    
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display=['blog_title','blog_body']
    

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display=['blog','comment']