from django.contrib import admin
from .models import Teacher, Student

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject']
    search_fields = ['name', 'subject']

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'display_teachers']
    search_fields = ['name']
    filter_horizontal = ['teachers']  # удобный виджет для ManyToMany
    
    def display_teachers(self, obj):
        return ", ".join([teacher.name for teacher in obj.teachers.all()])
    display_teachers.short_description = 'Учителя'