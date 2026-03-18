from django.shortcuts import render, redirect
from .models import Workout
from .forms import WorkoutForm

def workout_list(request):
    # Fetch all workout objects from the database
    workouts = Workout.objects.all().order_by('-date')

    # Send them to the 'list.html' template
    return render(request, 'logger/list.html', {'workouts': workouts})


def add_workout(request):
    if request.method == "POST":
        form = WorkoutForm(request.POST)
        if form.is_valid():
            form.save()  # This saves it to the DB!
            return redirect('workout_list')  # Send user back to the list
    else:
        form = WorkoutForm()

    return render(request, 'logger/add_workout.html', {'form': form})