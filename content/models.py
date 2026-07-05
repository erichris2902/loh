from django.db import models


class MasterData(models.Model):
    version = models.CharField(max_length=30, default="0.0.1")
    client_minimum_version = models.CharField(max_length=30, default="0.0.1")

    maintenance = models.BooleanField(default=False)
    maintenance_message = models.TextField(blank=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"MasterData {self.version}"


class CardType(models.TextChoices):
    UNIT = "UNIT", "Unit"
    SPELL = "SPELL", "Spell"


class CardRarity(models.TextChoices):
    COMMON = "COMMON", "Common"
    RARE = "RARE", "Rare"
    EPIC = "EPIC", "Epic"
    LEGENDARY = "LEGENDARY", "Legendary"


class DamageType(models.TextChoices):
    PHYSICAL = "PHYSICAL", "Physical"
    MAGIC = "MAGIC", "Magic"
    TRUE = "TRUE", "True"


class ClassDefinition(models.Model):
    class_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=80)
    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class FactionDefinition(models.Model):
    faction_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=80)
    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class TraitDefinition(models.Model):
    trait_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=80)
    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class SkillDefinition(models.Model):
    skill_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=80)
    description = models.TextField(blank=True)

    script_name = models.CharField(max_length=100, blank=True)
    icon_key = models.CharField(max_length=150, blank=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.skill_id} - {self.name}"


class CardDefinition(models.Model):
    card_id = models.CharField(max_length=50, unique=True)

    display_name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    card_type = models.CharField(
        max_length=20,
        choices=CardType.choices,
        default=CardType.UNIT,
    )

    rarity = models.CharField(
        max_length=20,
        choices=CardRarity.choices,
        default=CardRarity.COMMON,
    )

    required_class = models.ForeignKey(
        ClassDefinition,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="cards",
    )

    faction = models.ForeignKey(
        FactionDefinition,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="cards",
    )

    cooldown = models.PositiveIntegerField(default=0)

    damage_type = models.CharField(
        max_length=20,
        choices=DamageType.choices,
        default=DamageType.PHYSICAL,
    )

    attack = models.PositiveIntegerField(default=1)
    health = models.PositiveIntegerField(default=1)
    movement_speed = models.PositiveIntegerField(default=1)
    attack_range = models.PositiveIntegerField(default=1)

    artwork_key = models.CharField(max_length=150, blank=True)
    icon_key = models.CharField(max_length=150, blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["card_id"]

    def __str__(self):
        return f"{self.card_id} - {self.display_name}"


class CardTrait(models.Model):
    card = models.ForeignKey(
        CardDefinition,
        on_delete=models.CASCADE,
        related_name="card_traits",
    )

    trait = models.ForeignKey(
        TraitDefinition,
        on_delete=models.PROTECT,
        related_name="card_traits",
    )

    class Meta:
        unique_together = ("card", "trait")

    def __str__(self):
        return f"{self.card.card_id} - {self.trait.trait_id}"


class CardSkill(models.Model):
    card = models.ForeignKey(
        CardDefinition,
        on_delete=models.CASCADE,
        related_name="card_skills",
    )

    skill = models.ForeignKey(
        SkillDefinition,
        on_delete=models.PROTECT,
        related_name="card_skills",
    )

    value = models.IntegerField(null=True, blank=True)
    target_faction = models.ForeignKey(
        FactionDefinition,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="targeted_by_skills",
    )

    raw_code = models.CharField(max_length=100, blank=True)

    class Meta:
        unique_together = ("card", "skill", "value", "target_faction")

    def __str__(self):
        return self.raw_code or f"{self.card.card_id} - {self.skill.skill_id}"