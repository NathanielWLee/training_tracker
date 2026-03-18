from django import forms
from .models import Workout

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ['date', 'workout_type', 'distance', 'duration', 'notes']
        # Adding a calendar picker widget for the date field
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }