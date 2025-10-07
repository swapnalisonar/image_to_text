from django import forms
from .models import ImageText

class ImageUploadForm(forms.ModelForm):
    class Meta:
        model = ImageText
        fields = ('image',)
