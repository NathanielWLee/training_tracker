from django.db import models

class Workout(models.Model):
    # Defining the choices for a dropdown menu
    WORKOUT_TYPES = [
        ('SWIM', 'Swim'),
        ('BIKE', 'Bike'),
        ('RUN', 'Run'),
    ]

    date = models.DateField(help_text="When did you train?")
    workout_type = models.CharField(max_length=4, choices=WORKOUT_TYPES)
    distance = models.FloatField(help_text="Distance in miles")
    duration = models.DurationField(help_text="Total time (HH:MM:SS)")
    notes = models.TextField(blank=True, null=True, help_text="e.g., Canyon Endurace felt great today, or pacing was solid.")

    # This determines how the object is named in the database interface
    def __str__(self):
        return f"{self.date} - {self.get_workout_type_display()} ({self.distance} miles)"