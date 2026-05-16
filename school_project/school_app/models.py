from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.timezone import now

class User(AbstractUser):
    Roles = (
        ('teacher', 'Teacher'),
        ('student', 'Student')
    )
    role = models.CharField(max_length=10, choices = Roles)
    profile_photo = models.ImageField(
        upload_to='profile_photos/',
        default='profile_photos/default.png'
    )

class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    class_name = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.user.username

class Attendance(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField(default=now)
    present = models.BooleanField(default=True)

class Note(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='notes/')
    created_by = models.DateTimeField(auto_now_add=True)

class Timetable(models.Model):
    day = models.CharField(max_length=20)
    subject = models.CharField(max_length=100)
    date = models.DateField(default=now)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)

    def save(self, *args, **kwargs):
        self.day = self.date.strftime('%A')
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.day} - {self.subject}"