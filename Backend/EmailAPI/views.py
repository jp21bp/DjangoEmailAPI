from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.template import loader

from rest_framework import generics, status


def home(request):
    template = loader.get_template('Homepage/home.html')
    return HttpResponse(template.render())


