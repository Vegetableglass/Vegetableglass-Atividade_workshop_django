from django import forms
from .models import Pokemon, Move

class MoveForm(forms.ModelForm):
    class Meta:
        model = Move
        fields = ['name']
    
class PokemonForm(forms.ModelForm):
    class Meta:
        model = Pokemon
        fields = ['name', 'id', 'height', 'weight', 'types', 'moves']
        widgets = {'moves': forms.CheckboxSelectMultiple()}