from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.template import loader

import json
from datetime import timedelta
from .forms import *
from .gmail import getEmails, write_email,\
    check_availability, schedule_event

### Views
def home(request):
    template = loader.get_template('home.html')
    return HttpResponse(template.render())

def read(request):
    # if request.method == "POST":
    #     form = ReadForm(request.POST)
    #     if form.is_valid():
    #         # handle form.cleaned_data here (send email, save to DB, etc.)
    #         # For now, just render a success message.
    #         return render(request, "read.html", {
    #             "form": ReadForm(),  # empty form after submit
    #             "success": True,
    #         })
    if request.method == "POST":
        form = ReadForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            numEmails = cd['numEmails']
            emails = getEmails(numEmails)
            # return HttpResponse(json.dumps(emails))
            return JsonResponse(emails)
    else:
        form = ReadForm()

    return render(request, "read.html", {"form": form})


def send(request):
    if request.method == 'POST':
        form = SendForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            to = cd['to']
            subject = cd['subject']
            content = cd['content']
            response = write_email(to, subject, content)
            return render(request, "send.html", {
                "form": SendForm(),
                "success": True,
                "msg": response
            })
    else:
        form = SendForm()
    return render(request, "send.html", {"form": form})


def availability(request):
    if request.method == 'POST':
        form = AvailabilityForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            minutes = cd['minutes']
            start = cd['startDate'].isoformat()
            end = cd['endDate'] + timedelta(days=1)
            end = end.isoformat()
            start += 'T00:00:00-05:00'
            end += 'T00:00:00-05:00'
            # print(start)
            # print(end)
            times = check_availability(start, end, minutes)
            return render(request, 'availability.html', {
                "form": AvailabilityForm(),
                "times": times
            })
    else:
        form = AvailabilityForm()
    return render(request, 'availability.html', {'form': form})


def schedule(request):
    if request.method == "POST":
        form = ScheduleForm(request.POST)
        if form.is_valid():
            print('inside')
            cd = form.cleaned_data
            subject = cd['subject']
            date = cd['date'].isoformat()
            time_start = cd['time'].isoformat()
            duration = cd['duration']
            print(date, time_start, duration)
            confirmation = schedule_event(
                subject,
                date,
                time_start,
                duration
            )
            return render(request, 'schedule.html',{
                "form": ScheduleForm(),
                "confirmation": confirmation,
            })
    else:
        form = ScheduleForm()
    return render(request, "schedule.html", {"form": form})








