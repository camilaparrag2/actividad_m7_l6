from django import forms
from .models import Libro


class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = ["titulo", "autor", "anio"]
        widgets = {
            "titulo": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ingrese el título"}),
            "autor": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ingrese el autor"}),
            "anio": forms.NumberInput(attrs={"class": "form-control", "placeholder": "Ingrese el año"}),
        }
