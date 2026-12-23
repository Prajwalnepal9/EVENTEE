from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.shortcuts import redirect
from django.utils.text import slugify

from .models import Event
from .forms import EventForm


def home(request):
    featured_events = Event.objects.filter(
        is_featured=True
    )

    upcoming_events = Event.objects.filter(
        status='upcoming'
    )

    return render(request, 'home.html', {
        'featured_events': featured_events,
        'upcoming_events': upcoming_events,
    })


def event_list(request):
    events = Event.objects.all()

    return render(request, 'event_list.html', {
        'events': events
    })


def event_detail(request, slug):
    event = get_object_or_404(Event, slug=slug)

    return render(request, 'event_details.html', {
        'event': event
    })


def search_events(request):
    query = request.GET.get('q', '')

    events = Event.objects.filter(
        Q(title__icontains=query) |
        Q(description__icontains=query)
    )

    return render(request, 'search_results.html', {
        'events': events,
        'query': query
    })


def event_create(request):
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            base_slug = slugify(event.title)
            event.slug = base_slug
            suffix = 2
            while Event.objects.filter(slug=event.slug).exists():
                event.slug = f'{base_slug}-{suffix}'
                suffix += 1
            event.save()
            return redirect('events:event_detail', slug=event.slug)
    else:
        form = EventForm()

    return render(request, 'event_form.html', {
        'form': form,
        'action': 'Create',
    })


def event_update(request, slug):
    event = get_object_or_404(Event, slug=slug)
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            event = form.save(commit=False)
            base_slug = slugify(event.title)
            if event.slug != base_slug:
                event.slug = base_slug
                suffix = 2
                while Event.objects.filter(slug=event.slug).exclude(pk=event.pk).exists():
                    event.slug = f'{base_slug}-{suffix}'
                    suffix += 1
            event.save()
            return redirect('events:event_detail', slug=event.slug)
    else:
        form = EventForm(instance=event)

    return render(request, 'event_form.html', {
        'form': form,
        'event': event,
        'action': 'Edit',
    })


def event_delete(request, slug):
    event = get_object_or_404(Event, slug=slug)
    if request.method == 'POST':
        event.delete()
        return redirect('events:event_list')

    return render(request, 'event_confirm_delete.html', {
        'event': event,
    })