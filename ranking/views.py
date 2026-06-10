from django.shortcuts import render
from .models import Fighter

def fighter_list(request):
    fighters = Fighter.objects.all().order_by('p4p_rank')
    return render(request, 'ranking/fighter/list.html', {'fighters': fighters})