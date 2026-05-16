from django.contrib import admin
from .models import User, Attendance, Note, Timetable

admin.site.register(User)
admin.site.register(Attendance)
admin.site.register(Note)
admin.site.register(Timetable)
