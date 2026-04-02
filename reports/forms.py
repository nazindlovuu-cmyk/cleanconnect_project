from django import forms

from .models import Report

# Community areas — simple dropdown for residents (matches municipal style)
LOCATION_CHOICES = [
    ('', 'Select an area'),
    ('Extension 1', 'Extension 1'),
    ('Extension 2', 'Extension 2'),
    ('Extension 5', 'Extension 5'),
    ('Town centre', 'Town centre'),
    ('Industrial area', 'Industrial area'),
    ('Near community hall', 'Near community hall'),
    ('Other / not listed', 'Other / not listed'),
]


class ReportForm(forms.ModelForm):
    location = forms.ChoiceField(
        choices=LOCATION_CHOICES,
        label='Location',
        help_text='Choose the area that best matches where you saw the problem.',
    )

    class Meta:
        model = Report
        fields = ['issue_type', 'location', 'description', 'photo']
        widgets = {
            'issue_type': forms.Select(attrs={'class': 'gov-select'}),
            'description': forms.Textarea(
                attrs={
                    'rows': 5,
                    'class': 'gov-textarea',
                    'placeholder': 'Briefly describe what you saw (e.g. how long it has been there).',
                }
            ),
        }

    def clean_location(self):
        value = self.cleaned_data.get('location')
        if not value:
            raise forms.ValidationError('Please select an area.')
        return value
