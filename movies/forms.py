from django import forms
from .models import MovieRequest

class MovieRequestForm(forms.ModelForm):
    class Meta:
        model = MovieRequest
        fields = ["name", "description"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Movie name"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Why you want it / details"}),
        }
        labels = {"name": "Movie Name", "description": "Movie Description"}
