from django.shortcuts import render
from .models import Fighter, Organization, Event

def fighter_list(request):
    fighters = Fighter.objects.all().order_by('p4p_rank')
    return render(request, 'ranking/fighter/list.html', {'fighters': fighters})


def organization_list(request):
    organizations = Organization.objects.all()
    return render(request, 'ranking/organization/list.html', {'organizations': organizations})

def event_list(request):
    events = Event.objects.all().order_by('-date')
    return render(request, 'ranking/event/list.html', {'events': events})