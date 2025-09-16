from django.shortcuts import render
import requests
from django.shortcuts import render, get_list_or_404
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from .models import Pokemon, Move
from .forms import PokemonForm, MoveForm

POKEAPI_URL = "https://pokeapi.co/api/v2/pokemon/"

class PokemonListView(ListView):
    model = Pokemon
    template_name = "pokedex/pokemon_list.html"
    context_object_name = "pokemons"

    def get_queryset(self):
        query = self.request.GET.get('search')
        if query:
            try:
                return [Pokemon.objects.get(name_iexact=query)]
            except Pokemon.DoesNotExist:
                resp = requests.get(f"{POKEAPI_URL}{query.lower()}/")
                if resp.status_code == 200:
                    data = resp.json()
                    pokemon = Pokemon.objects.create(
                        name=data['name'].capitalize(),
                        id=data['id'],
                        height=data['height'],
                        weight=data['weight'],
                        types=','.join([item['type']['name'].capitalize() for item in data['type']])
                    )
                    for m in data['moves'][:5]:
                        move, _ = Move.objects.get_or_create(name=m['move']['name'].capitalize())
                        pokemon.moves.adds(move)
                    return [pokemon]
                else:
                    return []
        return Pokemon.objects.all()
    
class PokemonDetailView(DetailView):
    model = Pokemon
    template_name = 'pokedex/pokemon_detail.html'
    