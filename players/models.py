from django.conf import settings
from django.db import models


class PlayerClass(models.TextChoices):
    CAT_MAGE = "CAT_MAGE", "Cat Mage"
    DOG_WARRIOR = "DOG_WARRIOR", "Dog Warrior"
    AXOLOTL_PRIEST = "AXOLOTL_PRIEST", "Axolotl Priest"
    BIRD_ARCHER = "BIRD_ARCHER", "Bird Archer"
    FOX_ASSASSIN = "FOX_ASSASSIN", "Fox Assassin"


class PlayerProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="player_profile"
    )

    display_name = models.CharField(max_length=50, unique=True)
    selected_class = models.CharField(
        max_length=30,
        choices=PlayerClass.choices,
        default=PlayerClass.CAT_MAGE
    )

    level = models.PositiveIntegerField(default=1)
    experience = models.PositiveIntegerField(default=0)

    gold = models.PositiveIntegerField(default=0)
    gems = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.display_name