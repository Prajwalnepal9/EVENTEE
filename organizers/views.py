from django.shortcuts import render, get_object_or_404
from .models import Organizer


def organizer_detail(request, pk):

    organizer = get_object_or_404(Organizer, pk=pk)

    return render(request, 'organizer_detail.html', {
        'organizer': organizer
    })