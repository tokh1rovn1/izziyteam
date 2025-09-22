# core/forms.py
from django import forms
from .models import Group

class GroupCreateForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['service', 'name', 'description', 'telegram_username', 'max_members']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'max_members': forms.NumberInput(attrs={'min': 1}),
        }
        
