from django import forms
from .models import post
from  django.core.exceptions import ValidationError


class PostForm(forms.ModelForm):
  class Meta:
    model = post
    fields = ['title', 'content', 'featured_image', 'category', 'author']
    widgets = {
      'content': forms.Textarea(attrs={'rows': 10}),
    }
    help_text = {
      'title': 'The URL or slug is auto_generated from the title.',
    }

  def clean_title(self):
    title = self.cleaned_data.get('title', '').strip()
    if len(title) < 5:
      raise ValidationError('Use a real title.')
    return title
