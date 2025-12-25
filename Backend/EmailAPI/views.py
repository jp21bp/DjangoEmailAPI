from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.template import loader

from .forms import ReadForm

def home(request):
    template = loader.get_template('home.html')
    return HttpResponse(template.render())

def read(request):
    if request.method == "POST":
        form = ReadForm(request.POST)
        if form.is_valid():
            # handle form.cleaned_data here (send email, save to DB, etc.)
            # For now, just render a success message.
            return render(request, "read.html", {
                "form": ReadForm(),  # empty form after submit
                "success": True,
            })
    else:
        form = ReadForm()

    return render(request, "read.html", {"form": form})



def send(request):
    return
