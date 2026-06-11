from django import forms
from .models import Post
class LoginUser(forms.Form):
    username=forms.CharField(max_length=20)
    password=forms.CharField(widget=forms.PasswordInput)
class PostForm(forms.ModelForm):
    class Meta:
        model=Post
        fields=['text','created_at','updated_at']
