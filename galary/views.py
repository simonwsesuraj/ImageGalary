from django.shortcuts import render
from .models import Image

def image_list(request):
    image = Image.objects.all()
    return render(request, 'galary/image_list.html', {'images': image})
