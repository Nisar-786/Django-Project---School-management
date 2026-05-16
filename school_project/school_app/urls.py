from django.urls import path
from . import views

urlpatterns = [
    path('',views.dashboard, name='dashboard'),
    path('accounts/login/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('mark-attendance/',views.mark_attendance, name='mark_attendance'),
    path('update-attendance/<int:id>/', views.update_attendance, name='update_attendance'),
    path('delete-attendance/<int:id>/', views.delete_attendance, name='delete_attendance'),
    path('attendance/',views.view_attendance, name='view_attendance'),
    path('upload-note/',views.upload_note, name='upload_note'),
    path('update-note/<int:id>/', views.update_note, name='update_note'),
    path('delete-note/<int:id>/', views.delete_note, name='delete_note'),
    path('notes/',views.view_notes, name='view_notes'),
    path('view-timetable/',views.view_timetable, name='view_timetable'),
    path('add-timetable/',views.add_timetable, name='add_timetable'),
    path('update-timetable/<int:id>/', views.update_timetable, name='update_timetable'),
    path('delete-timetable/<int:id>/', views.delete_timetable, name='delete_timetable'),
    path('profile/',views.profile_update, name='profile_update'),
]