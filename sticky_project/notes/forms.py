from django import forms
from .models import Note

# Yeh form Note model se bana hai - ModelForm Django ka shortcut hai
class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        # Owner aur timestamps user ko nahi dikhate - sirf yeh teen fields
        fields = ['title', 'content', 'color']
        widgets = {
            # Color field ko color picker input banana
            'color': forms.TextInput(attrs={'type': 'color'}),
            # Content field thoda bara dikhao
            'content': forms.Textarea(attrs={'rows': 5}),
        }