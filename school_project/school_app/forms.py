from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import Note, Attendance, User, Timetable

class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        label="",
        widget=forms.EmailInput(attrs={
            'placeholder': 'Enter your email',
            'style': 'width:300px; height:40px; padding:10px; border-radius:30px;'
        })
    )

    role = forms.ChoiceField(
        label = "Role",
        choices=User.Roles,
        widget=forms.Select(attrs={
            'style': 'width:100px; height:40px; padding:10px; border-radius:30px;'
        })
    )
    password1 = forms.CharField(
        label="",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter password',
            'style': 'width:300px; height:40px; padding:10px; border-radius:30px;'
        })
    )

    password2 = forms.CharField(
        label="",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirm password',
            'style': 'width:300px; height:40px; padding:10px; border-radius:30px;'
        })
    )

    class Meta:
        model = User
        fields = ['email', 'role', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(username=email).exists():
            raise ValidationError("Email already registered")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data['email']
        user.role = self.cleaned_data['role']
        if commit:
            user.save()
        return user

class LoginForm(forms.Form):
    username = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Enter your username',
        'style': 'width: 300px; height: 40px; padding: 10px; border-radius:30px; text-align:center;'})
    )
    password = forms.CharField(
        label='',
        widget=forms.PasswordInput(
        attrs={'placeholder': 'Enter your password',
        'style': 'width: 300px; height: 40px; padding: 10px; border-radius:30px; text-align:center;'})
    )

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'file']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter note title',
                'style': 'width:300px; height:40px; padding:10px; border-radius:30px;'
             }),
             'file': forms.FileInput(attrs={
                'style': 'width:300px; height:40px; padding:10px; padding-left:20px; border-radius:30px; color:white'
             })}

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student', 'date', 'present']
        widgets = {
            'date': forms.DateInput(attrs={
                'type': 'date'
            })
        }

class TimetableForm(forms.ModelForm):
    class Meta:
        model = Timetable
        fields = ['date', 'subject']

class ProfileForm(forms.ModelForm):
    password = forms.CharField(required=False,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter new password',
            'style': 'width:300px; height:40px; padding:10px; border-radius:30px;'
        }))

    class Meta:
        model = User
        fields = ['username', 'password','profile_photo']
        help_texts = {
            'username': '',
        }
        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Enter username',
                'style': 'width:300px; height:40px; padding:10px; border-radius:30px;'
            }),}

    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get('password')
        if password:
            user.set_password(password)
        if commit:
            user.save()
        return user