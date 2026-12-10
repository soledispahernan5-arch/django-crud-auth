
from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'important']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control nova-input',
                'placeholder': 'Ej. Estudiar programación',
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control nova-input',
                'placeholder': 'Describe los detalles de tu tarea...',
                'rows': 4,
            }),

            'important': forms.CheckboxInput(attrs={
                'class': 'form-check-input nova-checkbox',
            }),
        }

        labels = {
            'title': 'Nombre de la tarea',
            'description': 'Descripción',
            'important': 'Marcar como importante',
        }
