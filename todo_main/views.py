from django.shortcuts import redirect, render


def home(request):
    # Placeholder context so the template renders without a Task model yet.
    return render(
        request,
        'home.html',
        {
            'tasks': [],
            'completed_tasks': [],
        },
    )


def addTask(request):
    return redirect('home')


def mark_as_done(request, pk):
    return redirect('home')


def mark_as_undone(request, pk):
    return redirect('home')


def delete_task(request, task_id):
    return redirect('home')


def edit_task(request, task_id):
    return redirect('home')
