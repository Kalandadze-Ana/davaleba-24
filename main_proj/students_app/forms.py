from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    age = forms.IntegerField(
        min_value=16,
        max_value=60,
        widget=forms.NumberInput(attrs={
            'placeholder': 'შეიყვანეთ ასაკი'
        })
    )

    class Meta:
        model = Student

        fields = ['first_name', 'last_name', 'email', 'age', 'course']

        widgets = {
            'first_name': forms.TextInput(attrs={
                'placeholder': 'შეიყვანეთ სახელი'
            }),

            'last_name': forms.TextInput(attrs={
                'placeholder': 'შეიყვანეთ გვარი'
            }),

            'email': forms.EmailInput(attrs={
                'placeholder': 'შეიყვანეთ ელფოსტა'
            }),

            'course': forms.TextInput(attrs={
                'placeholder': 'შეიყვანეთ კურსი'
            }),
        }