from django import forms
from .models import Usuario


class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = [
            'documento',
            'nombre',
            'apellido',
            'correo',
            'telefono',
            'direccion',
            'estado',
        ]
        labels = {
            'documento': 'Número de documento',
            'nombre': 'Nombres',
            'apellido': 'Apellidos',
            'correo': 'Correo electrónico personal',
            'telefono': 'Teléfono/Celular',
            'direccion': 'Dirección de la residencia',
            'estado': 'Usuario activo en el sistema',
        }
        widgets = {
            'documento': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. 10522345678'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Juan'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Pérez'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Ej. juan@example.com'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. 3001234567'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Calle 123 #45-67'}),
            'estado': forms.CheckboxInput(attrs={'class': 'form-check-input', 'role': 'switch'}),
        }

    def clean_documento(self):
        documento = self.cleaned_data.get('documento')
        if documento and not documento.isdigit():
            raise forms.ValidationError("El número de documento debe contener únicamente dígitos.")
        return documento