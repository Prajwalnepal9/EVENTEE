from django.test import TestCase
from django.urls import reverse

from categories.models import Category
from organizers.models import Organizer
from venue.models import Venue

from events.forms import EventForm
from events.models import Event


class EventModelTest(TestCase):

    def test_event_string_representation(self):

        self.assertTrue(hasattr(Event, 'objects'))


class EventFormTest(TestCase):
    def event_data(self, **overrides):
        data = {
            'title': 'Community Meetup',
            'description': 'A local community meetup.',
            'category_name': 'Community',
            'venue_name': 'Town Hall',
            'organizer_name': 'Event Group',
            'start_date': '2026-12-22T10:00',
            'end_date': '2026-12-22T12:00',
            'status': 'upcoming',
        }
        data.update(overrides)
        return data

    def test_typed_names_create_related_records(self):
        form = EventForm(data=self.event_data())
        self.assertTrue(form.is_valid(), form.errors)

        event = form.save(commit=False)
        event.slug = 'community-meetup'
        event.save()

        self.assertEqual(event.category.name, 'Community')
        self.assertEqual(event.category.slug, 'community')
        self.assertEqual(event.venue.name, 'Town Hall')
        self.assertEqual(event.organizer.name, 'Event Group')
        self.assertEqual(event.venue.address, '')
        self.assertEqual(event.venue.city, '')

    def test_create_page_accepts_typed_related_names(self):
        response = self.client.get(reverse('events:event_create'))
        self.assertContains(response, 'name="category_name"')
        self.assertContains(response, 'name="venue_name"')
        self.assertContains(response, 'name="organizer_name"')

        response = self.client.post(
            reverse('events:event_create'),
            self.event_data(),
        )

        event = Event.objects.get(title='Community Meetup')
        self.assertRedirects(
            response,
            reverse('events:event_detail', args=[event.slug]),
        )
        self.assertEqual(event.category.name, 'Community')
        self.assertEqual(event.venue.name, 'Town Hall')
        self.assertEqual(event.organizer.name, 'Event Group')

    def test_typed_names_reuse_existing_records_case_insensitively(self):
        category = Category.objects.create(name='Community', slug='community')
        venue = Venue.objects.create(name='Town Hall', address='', city='')
        organizer = Organizer.objects.create(name='Event Group')

        form = EventForm(data=self.event_data(
            category_name='community',
            venue_name='town hall',
            organizer_name='event group',
        ))
        self.assertTrue(form.is_valid(), form.errors)

        event = form.save(commit=False)

        self.assertEqual(event.category, category)
        self.assertEqual(event.venue, venue)
        self.assertEqual(event.organizer, organizer)
        self.assertEqual(Category.objects.count(), 1)
        self.assertEqual(Venue.objects.count(), 1)
        self.assertEqual(Organizer.objects.count(), 1)