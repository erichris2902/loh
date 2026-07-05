from django.db import models
from players.models import PlayerProfile
from content.models import CardDefinition

class PlayerCard(models.Model):
    player = models.ForeignKey(
        PlayerProfile,
        on_delete=models.CASCADE,
        related_name="cards"
    )

    card = models.ForeignKey(
        CardDefinition,
        on_delete=models.PROTECT,
        related_name="owners"
    )

    quantity = models.PositiveIntegerField(default=0)
    level = models.PositiveIntegerField(default=1)
    experience = models.PositiveIntegerField(default=0)

    obtained_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("player", "card")

    def __str__(self):
        return f"{self.player} - {self.card.card_id} x{self.quantity}"