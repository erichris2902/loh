from django.contrib import admin
from .models import (
    MasterData,
    ClassDefinition,
    FactionDefinition,
    TraitDefinition,
    SkillDefinition,
    CardDefinition,
    CardTrait,
    CardSkill,
)


@admin.register(MasterData)
class MasterDataAdmin(admin.ModelAdmin):
    list_display = [
        "version",
        "client_minimum_version",
        "maintenance",
        "updated_at",
    ]


@admin.register(ClassDefinition)
class ClassDefinitionAdmin(admin.ModelAdmin):
    list_display = ["class_id", "name", "is_active"]
    search_fields = ["class_id", "name"]
    list_filter = ["is_active"]


@admin.register(FactionDefinition)
class FactionDefinitionAdmin(admin.ModelAdmin):
    list_display = ["faction_id", "name", "is_active"]
    search_fields = ["faction_id", "name"]
    list_filter = ["is_active"]


@admin.register(TraitDefinition)
class TraitDefinitionAdmin(admin.ModelAdmin):
    list_display = ["trait_id", "name", "is_active"]
    search_fields = ["trait_id", "name"]
    list_filter = ["is_active"]


@admin.register(SkillDefinition)
class SkillDefinitionAdmin(admin.ModelAdmin):
    list_display = ["skill_id", "name", "script_name", "is_active"]
    search_fields = ["skill_id", "name", "script_name"]
    list_filter = ["is_active"]


class CardTraitInline(admin.TabularInline):
    model = CardTrait
    extra = 0


class CardSkillInline(admin.TabularInline):
    model = CardSkill
    extra = 0


@admin.register(CardDefinition)
class CardDefinitionAdmin(admin.ModelAdmin):
    list_display = [
        "card_id",
        "display_name",
        "card_type",
        "rarity",
        "required_class",
        "faction",
        "cooldown",
        "attack",
        "health",
        "movement_speed",
        "attack_range",
        "is_active",
    ]

    search_fields = [
        "card_id",
        "display_name",
        "description",
    ]

    list_filter = [
        "card_type",
        "rarity",
        "required_class",
        "faction",
        "damage_type",
        "is_active",
    ]

    inlines = [
        CardTraitInline,
        CardSkillInline,
    ]