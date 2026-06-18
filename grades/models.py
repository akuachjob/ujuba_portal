from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from accounts.models import User
from courses.models import Course, Enrollment


class AcademicSemester(models.Model):

    class Semester(models.TextChoices):
        FIRST = 'FIRST', 'First Semester'
        SECOND = 'SECOND', 'Second Semester'

    year = models.PositiveIntegerField()
    semester = models.CharField(
        max_length=10,
        choices=Semester.choices
    )
    is_current = models.BooleanField(default=False)
    start_date = models.DateField()
    end_date = models.DateField()

    class Meta:
        unique_together = ('year', 'semester')
        ordering = ['-year', 'semester']

    def __str__(self):
        return f"{self.get_semester_display()} {self.year}"

    def save(self, *args, **kwargs):
        if self.is_current:
            AcademicSemester.objects.filter(
                is_current=True
            ).exclude(pk=self.pk).update(is_current=False)
        super().save(*args, **kwargs)


class Grade(models.Model):

    class LetterGrade(models.TextChoices):
        A = 'A', 'A'
        B = 'B', 'B'
        C = 'C', 'C'
        D = 'D', 'D'
        F = 'F', 'F'

    enrollment = models.OneToOneField(
        Enrollment,
        on_delete=models.CASCADE,
        related_name='grade'
    )
    semester = models.ForeignKey(
        AcademicSemester,
        on_delete=models.CASCADE,
        related_name='grades'
    )
    score = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    letter_grade = models.CharField(
        max_length=2,
        choices=LetterGrade.choices,
        blank=True
    )
    posted_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        limit_choices_to={'role': 'LECTURER'},
        related_name='grades_posted'
    )
    posted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    remarks = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        self.letter_grade = self.calculate_letter_grade()
        super().save(*args, **kwargs)

    def calculate_letter_grade(self):
        if self.score >= 70:
            return 'A'
        elif self.score >= 60:
            return 'B'
        elif self.score >= 50:
            return 'C'
        elif self.score >= 40:
            return 'D'
        else:
            return 'F'

    def __str__(self):
        return f"{self.enrollment} → {self.letter_grade} ({self.score})"


class AcademicStatus(models.Model):

    class Status(models.TextChoices):
        GOOD_STANDING = 'GOOD_STANDING', 'Good Standing'
        PROBATION = 'PROBATION', 'Academic Probation'
        SUSPENDED = 'SUSPENDED', 'Suspended'
        GRADUATED = 'GRADUATED', 'Graduated'

    student = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'STUDENT'},
        related_name='academic_status'
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.GOOD_STANDING
    )
    gpa = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        default=0.00
    )
    total_credits_earned = models.PositiveIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student.get_full_name()} - {self.status} (GPA: {self.gpa})"