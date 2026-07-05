from rest_framework import serializers
from .models import (
    MasterData,
    ClassDefinition,
    FactionDefinition,
    TraitDefinition,
    SkillDefinition,
    CardDefinition,
)


class MasterDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = MasterData
        fields = [
            "id",
            "version",
            "updated_at",
        ]


class ClassDefinitionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClassDefinition
        fields = "__all__"


class FactionDefinitionSerializer(serializers.ModelSerializer):
    class Meta:
        model = FactionDefinition
        fields = "__all__"


class TraitDefinitionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TraitDefinition
        fields = "__all__"


class SkillDefinitionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillDefinition
        fields = "__all__"


class CardDefinitionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CardDefinition
        fields = "__all__"