from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils.dateparse import parse_date

from .models import Goal


@login_required
def goal_list(request):
    goals = Goal.objects.filter(user=request.user).order_by('target_date')
    return render(request, 'goals/goal_list.html', {'goals': goals})


@login_required
def add_goal(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        target_date = parse_date(request.POST.get('target_date', ''))
        status = request.POST.get('status', 'Not Started')

        valid_statuses = dict(Goal.STATUS_CHOICES)

        if title and target_date and status in valid_statuses:
            Goal.objects.create(
                user=request.user,
                title=title,
                description=description,
                target_date=target_date,
                status=status
            )
            return redirect('goal_list')

        return render(request, 'goals/add_goal.html', {
            'error': 'Please enter a valid title, target date and status.'
        })

    return render(request, 'goals/add_goal.html')


@login_required
def edit_goal(request, goal_id):
    goal = get_object_or_404(Goal, id=goal_id, user=request.user)

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        target_date = parse_date(request.POST.get('target_date', ''))
        status = request.POST.get('status')

        valid_statuses = dict(Goal.STATUS_CHOICES)

        if title and target_date and status in valid_statuses:
            goal.title = title
            goal.description = description
            goal.target_date = target_date
            goal.status = status
            goal.save()
            return redirect('goal_list')

    return render(request, 'goals/edit_goal.html', {'goal': goal})


@login_required
@require_POST
def delete_goal(request, goal_id):
    goal = get_object_or_404(Goal, id=goal_id, user=request.user)
    goal.delete()
    return redirect('goal_list')
