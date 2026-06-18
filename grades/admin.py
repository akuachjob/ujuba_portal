from django.contrib import admin
from .models import AcademicSemester, Grade, AcademicStatus


@admin.register(AcademicSemester)
class AcademicSemesterAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'start_date', 'end_date', 'is_current')
    list_filter = ('is_current', 'semester')


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('enrollment', 'semester', 'score', 'letter_grade', 'posted_by', 'posted_at')
    list_filter = ('letter_grade', 'semester')
    search_fields = ('enrollment__student__username',)
    readonly_fields = ('letter_grade', 'posted_at', 'updated_at')


@admin.register(AcademicStatus)
class AcademicStatusAdmin(admin.ModelAdmin):
    list_display = ('student', 'status', 'gpa', 'total_credits_earned', 'updated_at')
    list_filter = ('status',)
    search_fields = ('student__username', 'student__first_name')