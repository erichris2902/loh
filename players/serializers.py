from rest_framework import serializers
from django.contrib.auth.models import User
from .models import PlayerProfile


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField(required=False, allow_blank=True)
    password = serializers.CharField(write_only=True, min_length=8)
    display_name = serializers.CharField(max_length=50)
    selected_class = serializers.CharField()

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Este username ya está en uso.")
        return value

    def validate_display_name(self, value):
        if PlayerProfile.objects.filter(display_name=value).exists():
            raise serializers.ValidationError("Este display name ya está en uso.")
        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email", ""),
            password=validated_data["password"],
        )

        PlayerProfile.objects.create(
            user=user,
            display_name=validated_data["display_name"],
            selected_class=validated_data["selected_class"],
            gold=500,
            gems=0,
        )

        return user


class PlayerProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = PlayerProfile
        fields = [
            "id",
            "username",
            "display_name",
            "selected_class",
            "level",
            "experience",
            "gold",
            "gems",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "username",
            "level",
            "experience",
            "gold",
            "gems",
            "created_at",
            "updated_at",
        ]