from django import forms
from apps.posts.models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'image', 'is_published']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Mi primer post'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Escribe aquí tu contenido...'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
            'is_published': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
