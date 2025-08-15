# events/views.py
# 2025-08-13 — list events

from django.shortcuts import render
from .models import Event
from django.http import JsonResponse

def calendar_view(request):
    return render(request, 'events/calendar.html')

def event_list_json(request):
    events = Event.objects.all()
    event_data = []
    for event in events:
        event_data.append({
            'title': event.title,
            'start': event.start_time.strftime("%Y-%m-%dT%H:%M:%S"),
            'end': event.end_time.strftime("%Y-%m-%dT%H:%M:%S"),
        })
    return JsonResponse(event_data, safe=False)