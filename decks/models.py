from django.db import models
from players.models import PlayerProfile, PlayerClass
from content.models import CardDefinition

class Deck(models.Model):
    player = models.ForeignKey(
        PlayerProfile,
        on_delete=models.CASCADE,
        related_name="decks"
    )

    name = models.CharField(max_length=80)

    player_class = models.CharField(
        max_length=30,
        choices=PlayerClass.choices
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("player", "name")

    def __str__(self):
        return f"{self.player.display_name} - {self.name}"


class DeckCard(models.Model):
    deck = models.ForeignKey(
        Deck,
        on_delete=models.CASCADE,
        related_name="cards"
    )

    card = models.ForeignKey(
        CardDefinition,
        on_delete=models.PROTECT
    )

    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = ("deck", "card")

    def __str__(self):
        return f"{self.deck.name} - {self.card.card_id} x{self.quantity}"