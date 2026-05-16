from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash
from .models import Student, Teacher, Attendance, Note, Timetable
from .forms import *

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()

            if user.role == 'student':
                Student.objects.create(user=user)
            else:
                Teacher.objects.create(user=user)

            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})

def login_view(request):
    error = None
    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            print(username, password)
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                error = 'Invalid username or password'

    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form, 'error': error})


@login_required
def dashboard(request):
    if request.user.role == 'teacher':
        return render(request, 'teacher_dashboard.html')
    else:
        return render(request, 'student_dashboard.html')

@login_required
def mark_attendance(request):
    if request.user.role != 'teacher':
        return redirect('dashboard')
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_attendance')
    else:
        form = AttendanceForm()
        records = Attendance.objects.all()
    return render(request, 'view_attendance.html', {'form': form,'records':records})

@login_required
def update_attendance(request, id):
    attendance = Attendance.objects.get(id=id)

    if request.user.role != 'teacher':
        return redirect('dashboard')
    if request.method == 'POST':
        form = AttendanceForm(request.POST, instance=attendance)
        if form.is_valid():
            form.save()
            return redirect('view_attendance')
    else:
        form = AttendanceForm(instance=attendance)
    records = Attendance.objects.all()
    return render(request, 'view_attendance.html', {
        'form': form,
        'records': records})

@login_required
def delete_attendance(request, id):
    attendance = Attendance.objects.get(id=id)
    if request.user.role != 'teacher':
        return redirect('dashboard')
    attendance.delete()
    return redirect('view_attendance')

@login_required
def view_attendance(request):
    if request.user.role == 'teacher':
        records = Attendance.objects.all()
        form = AttendanceForm()
        return render(request, 'view_attendance.html', {
            'records': records,
            'form': form})

    else:
        records = Attendance.objects.filter(student=request.user)
        return render(request, 'view_attendance.html', {
            'records': records})

# @login_required
# def view_attendance(request):
#     records = Attendance.objects.filter(student=request.user)
#     return render(request, 'view_attendance.html',{'records':records})

@login_required
def upload_note(request):
    if request.user.role != 'teacher':
        return redirect('dashboard')
    
    teacher = Teacher.objects.get(user=request.user)
    if request.method == 'POST':
        form = NoteForm(request.POST, request.FILES)
        if form.is_valid():
            note = form.save(commit=False)
            note.teacher = teacher
            note.save()
            return redirect('dashboard')
    else:
        form = NoteForm()

    notes = Note.objects.all()
    return render(request, 'upload_note.html', {'form': form,'notes':notes})

@login_required
def update_note(request, id):
    note = Note.objects.get(id=id)

    if request.user.role != 'teacher':
        return redirect('dashboard')

    teacher = Teacher.objects.get(user=request.user)
    if request.method == 'POST':
        form = NoteForm(request.POST, request.FILES, instance=note)
        if form.is_valid():
            form.save()
            return redirect('upload_note')
    else:
        form = NoteForm(instance=note)

    notes = Note.objects.all()
    return render(request, 'upload_note.html', {'form': form,'notes':notes})

@login_required
def delete_note(request, id):
    note = Note.objects.get(id=id)

    if request.user.role != 'teacher':
        return redirect('dashboard')

    note.delete()
    return redirect('upload_note')

@login_required
def view_notes(request):
    notes = Note.objects.all()
    return render(request, 'view_notes.html',{'notes':notes})

@login_required
def add_timetable(request):
    if request.user.role != 'teacher':
        return redirect('dashboard')

    teacher, created = Teacher.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = TimetableForm(request.POST)
        if form.is_valid():
            timetable = form.save(commit=False)
            timetable.teacher = teacher
            timetable.save()
            return redirect('add_timetable')
    else:
        form = TimetableForm()
    data = Timetable.objects.all().order_by('date')

    return render(request, 'add_timetable.html', {'form': form, 'data': data})

@login_required
def update_timetable(request, id):
    timetable = Timetable.objects.get(id=id)

    if request.user.role != 'teacher':
        return redirect('dashboard')

    teacher = Teacher.objects.get(user=request.user)

    if request.method == 'POST':
        form = TimetableForm(request.POST, instance=timetable)

        if form.is_valid():
            updated = form.save(commit=False)
            updated.teacher = teacher
            updated.save()
            return redirect('add_timetable')

    else:
        form = TimetableForm(instance=timetable)

    data = Timetable.objects.all().order_by('date')

    return render(request, 'add_timetable.html', {
        'form': form,
        'data': data
    })

@login_required
def delete_timetable(request, id):
    timetable = Timetable.objects.get(id=id)

    if request.user.role != 'teacher':
        return redirect('dashboard')

    timetable.delete()
    return redirect('add_timetable')

@login_required
def view_timetable(request):
    data = Timetable.objects.all().order_by('date')
    return render(request, 'view_timetable.html',{'data':data})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def profile_update(request):
    show_form = request.GET.get('edit')

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=request.user)

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return redirect('profile_update')

    else:
        form = ProfileForm(instance=request.user)
    return render(request, 'profile.html', {
        'form': form,
        'show_form': show_form})