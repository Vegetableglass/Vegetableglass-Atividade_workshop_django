from django.urls import path
from .views import PokemonListView, PokemonDetailView, PokemonCreateView, PokemonUpdateView, PokemonDeleteView, MoveListView, MoveDetailView, MoveCreateView, MoveUpdateView, MoveDeleteView

urlpatterns = [
    # Pokémon
    path('pokemons/', PokemonListView.as_view(), name='pokemon_list'),
    path('pokemons/create/', PokemonCreateView.as_view(), name='pokemon_create'),
    path('pokemons/<int:pk>/', PokemonDetailView.as_view(), name='pokemon_detail'),
    path('pokemons/<int:pk>/update/', PokemonUpdateView.as_view(), name='pokemon_update'),
    path('pokemons/<int:pk>/delete/', PokemonDeleteView.as_view(), name='pokemon_delete'),

    # Moves
    path('moves/', MoveListView.as_view(), name='move_list'),
    path('moves/create/', MoveCreateView.as_view(), name='move_create'),
    path('moves/<int:pk>/', MoveDetailView.as_view(), name='move_detail'),
    path('moves/<int:pk>/update/', MoveUpdateView.as_view(), name='move_update'),
    path('moves/<int:pk>/delete/', MoveDeleteView.as_view(), name='move_delete'),
]
