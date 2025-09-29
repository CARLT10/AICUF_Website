# forms.py
from django import forms
from .models import MoodFeedback

class MoodFeedbackForm(forms.ModelForm):
    class Meta:
        model = MoodFeedback
        fields = ['mood', 'comment']
        widgets = {
            'mood': forms.HiddenInput(),
            'comment': forms.Textarea(attrs={'placeholder': 'Any additional thoughts?', 'rows': 2}),
        }
