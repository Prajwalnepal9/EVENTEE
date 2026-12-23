from django.shortcuts import render, get_object_or_404
from .models import Venue


def venue_detail(request, pk):

    venue = get_object_or_404(Venue, pk=pk)

    return render(request, 'venue_detail.html', {
        'venue': venue
    })