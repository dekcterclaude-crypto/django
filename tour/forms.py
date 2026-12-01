from django import forms
from .models import Tour


class TourForm(forms.ModelForm):
    class Meta:
        model = Tour
        fields = ['title', 'leader', 'categories']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название тура'
            }),
            'leader': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите имя руководителя'
            }),
            'categories': forms.SelectMultiple(attrs={
                'class': 'form-control'
            }),
        }
