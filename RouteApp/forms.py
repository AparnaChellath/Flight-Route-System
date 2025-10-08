from django import forms
from .models import AirportRoute

class AirportRouteForm(forms.ModelForm):
    class Meta:
        model=AirportRoute
        fields=('airport_code','position','duration')

class NthNodeSearchForm(forms.Form):
    airport_code = forms.CharField(max_length=100)
    direction = forms.ChoiceField(choices=[('left', 'Left'), ('right', 'Right')])
    n = forms.IntegerField(min_value=1)

class ShortestBetweenForm(forms.Form):
    airport1 = forms.CharField(max_length=100)
    airport2 = forms.CharField(max_length=100)