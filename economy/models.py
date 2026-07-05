from django.db import models
from players.models import PlayerProfile


class CurrencyType(models.TextChoices):
    GOLD = "GOLD", "Gold"
    GEMS = "GEMS", "Gems"


class CurrencyReason(models.TextChoices):
    INITIAL_GRANT = "INITIAL_GRANT", "Initial Grant"
    CAMPAIGN_REWARD = "CAMPAIGN_REWARD", "Campaign Reward"
    PACK_PURCHASE = "PACK_PURCHASE", "Pack Purchase"
    SHOP_PURCHASE = "SHOP_PURCHASE", "Shop Purchase"
    ADMIN_ADJUSTMENT = "ADMIN_ADJUSTMENT", "Admin Adjustment"


class CurrencyTransaction(models.Model):
    player = models.ForeignKey(
        PlayerProfile,
        on_delete=models.CASCADE,
        related_name="currency_transactions"
    )

    currency_type = models.CharField(
        max_length=20,
        choices=CurrencyType.choices
    )

    amount = models.IntegerField()

    reason = models.CharField(
        max_length=50,
        choices=CurrencyReason.choices
    )

    balance_after = models.IntegerField()

    metadata = models.JSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.player} {self.currency_type} {self.amount}"