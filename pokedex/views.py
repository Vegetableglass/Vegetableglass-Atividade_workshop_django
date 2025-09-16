from django.urls import reverse_lazy
import requests
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from .models import Pokemon, Move
from .forms import PokemonForm, MoveForm

POKEAPI_URL = "https://pokeapi.co/api/v2/pokemon/"

class PokemonListView(ListView):
    model = Pokemon
    template_name = "pokemon_list.html"
    context_object_name = "pokemons"

    def get_queryset(self):
        query = self.request.GET.get('search')
        if query:
            try:
                return [Pokemon.objects.get(name__iexact=query)]
            except Pokemon.DoesNotExist:
                resp = requests.get(f"{POKEAPI_URL}{query.lower()}/")
                if resp.status_code == 200:
                    data = resp.json()
                    pokemon = Pokemon.objects.create(
                        name=data['name'].capitalize(),
                        id=data['id'],
                        height=data['height'],
                        weight=data['weight'],
                        types=','.join([item['type']['name'].capitalize() for item in data['types']])
                    )
                    for m in data['moves'][:5]:
                        move, _ = Move.objects.get_or_create(name=m['move']['name'].capitalize())
                        pokemon.moves.add(move)
                    return [pokemon]
                else:
                    return []
        return Pokemon.objects.all()
    
class PokemonDetailView(DetailView):
    model = Pokemon
    template_name = 'pokemon_detail.html'
    context_object_name = 'pokemon'

class PokemonCreateView(CreateView):
    model = Pokemon
    form_class = PokemonForm
    template_name = 'pokemon_form.html'
    success_url = reverse_lazy('pokemon_list')

class PokemonUpdateView(UpdateView):
    model = Pokemon
    form_class = PokemonForm
    template_name = 'pokemon_form.html'
    success_url = reverse_lazy('pokemon_list')

class PokemonDeleteView(DeleteView):
    model = Pokemon
    template_name = 'pokemon_confirm_delete.html'
    success_url = reverse_lazy('pokemon_list')

class MoveListView(ListView):
    model = Move
    template_name = 'move_list.html'
    context_object_name = 'moves'

class MoveDetailView(DetailView):
    model = Move
    template_name = 'move_detail.html'
    context_object_name = 'move'

class MoveCreateView(CreateView):
    model = Move
    form_class = MoveForm
    template_name = 'move_form.html'
    success_url = reverse_lazy('move_list')

class MoveUpdateView(UpdateView):
    model = Move
    form_class = MoveForm
    template_name = 'move_form.html'
    success_url = reverse_lazy('move_list')

class MoveDeleteView(DeleteView):
    model = Move
    template_name = 'move_confirm_delete.html'
    success_url = reverse_lazy('move_list')
