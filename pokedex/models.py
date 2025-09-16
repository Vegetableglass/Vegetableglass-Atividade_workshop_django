from django.db import models

# Create your models here.
class Move(models.Model):
    name = models.CharField(max_length=30, unique=True)
    
    def __str__(self):
        return self.name
    
class Pokemon(models.Model):
    name = models.CharField(max_length=30)
    id = models.PositiveBigIntegerField(unique=True, primary_key=True)
    height = models.IntegerField(null=True, blank=True)
    weight = models.IntegerField(null=True, blank=True)
    types = models.CharField(max_length=20)
    moves = models.ManyToManyField(Move, related_name="pokemons", blank=True)
    
    def __str__(self):
        return f"{self.name} (#{id})"