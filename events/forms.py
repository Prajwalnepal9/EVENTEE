from django import forms
from django.utils.text import slugify

from categories.models import Category
from organizers.models import Organizer
from venue.models import Venue

from .models import Event


class EventForm(forms.ModelForm):
    category_name = forms.CharField(
        label='Category',
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Enter a category'}),
    )
    venue_name = forms.CharField(
        label='Venue',
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Enter a venue'}),
    )
    organizer_name = forms.CharField(
        label='Organizer',
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Enter an organizer'}),
    )

    class Meta:
        model = Event
        fields = [
            'title',
            'description',
            'image',
            'category_name',
            'venue_name',
            'organizer_name',
            'start_date',
            'end_date',
            'is_featured',
            'status',
        ]

        widgets = {
            'start_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            ),

            'end_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            ),

            'description': forms.Textarea(
                attrs={'rows': 5}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.initial.setdefault(
                'category_name',
                self.instance.category.name if self.instance.category else '',
            )
            self.initial.setdefault(
                'venue_name',
                self.instance.venue.name if self.instance.venue else '',
            )
            self.initial.setdefault(
                'organizer_name',
                self.instance.organizer.name if self.instance.organizer else '',
            )

    def save(self, commit=True):
        event = super().save(commit=False)
        event.category = self._get_category(self.cleaned_data['category_name'])
        event.venue = self._get_venue(self.cleaned_data['venue_name'])
        event.organizer = self._get_organizer(self.cleaned_data['organizer_name'])

        if commit:
            event.save()
            self.save_m2m()
        return event

    @staticmethod
    def _get_category(name):
        name = name.strip()
        if not name:
            return None

        category = Category.objects.filter(name__iexact=name).first()
        if category:
            return category

        base_slug = slugify(name) or 'category'
        slug = base_slug
        suffix = 2
        while Category.objects.filter(slug=slug).exists():
            slug = f'{base_slug}-{suffix}'
            suffix += 1
        return Category.objects.create(name=name, slug=slug)

    @staticmethod
    def _get_venue(name):
        name = name.strip()
        if not name:
            return None

        venue = Venue.objects.filter(name__iexact=name).first()
        if venue:
            return venue
        return Venue.objects.create(name=name, address='', city='')

    @staticmethod
    def _get_organizer(name):
        name = name.strip()
        if not name:
            return None

        organizer = Organizer.objects.filter(name__iexact=name).first()
        if organizer:
            return organizer
        return Organizer.objects.create(name=name)